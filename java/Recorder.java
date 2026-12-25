import com.sun.jdi.*;
import com.sun.jdi.connect.*;
import com.sun.jdi.event.*;
import com.sun.jdi.request.*;
import java.io.File;
import java.nio.file.*;
import java.util.*;

/** Runs a Java program line by line in a second Java machine and writes down every line, variable, object and output.
 *  java Recorder.java classesDir MainClass source.java limit out.json stdin [-Jjvmarg ...] [args ...] */
public class Recorder {
    static VirtualMachine vm;
    static ThreadReference main;
    static String src;
    static Map<Long, String> names = new HashMap<>();
    static Map<Long, ObjectReference> shown = new LinkedHashMap<>();

    static String esc(String s) {
        StringBuilder b = new StringBuilder("\"");
        for (char c : s.toCharArray()) {
            if (c == '"' || c == '\\') b.append('\\').append(c);
            else if (c < 32) b.append(String.format("\\u%04x", (int) c));
            else b.append(c);
        }
        return b.append('"').toString();
    }
    static String quote(String s) {
        s = s.replace("\n", "\\n").replace("\t", "\\t");
        return "\"" + (s.length() > 30 ? s.substring(0, 30) + "…" : s) + "\"";
    }
    static boolean mine(ReferenceType t) {
        try { return t.sourceName().equals(src); } catch (Exception e) { return false; }
    }
    static String call(ObjectReference o) {
        try {
            List<Method> m = o.referenceType().methodsByName("toString", "()Ljava/lang/String;");
            Value v = o.invokeMethod(main, m.get(0), List.of(), ObjectReference.INVOKE_SINGLE_THREADED);
            return v == null ? "null" : ((StringReference) v).value();
        } catch (Exception e) { return null; }
    }
    static String simple(ReferenceType t) {
        String n = t.name(); n = n.substring(n.lastIndexOf('.') + 1);
        return n.contains("$") && !n.matches(".*\\$\\d*$") ? n.substring(n.lastIndexOf('$') + 1) : n;
    }
    /** Returns text, or a JSON array for a row of boxes. */
    static Object show(Value v, boolean top) {
        if (v == null) return "null";
        if (v instanceof CharValue c) { char x = c.value(); return x == '\n' ? "'\\n'" : x == 0 ? "'\\0'" : "'" + x + "'"; }
        if (v instanceof PrimitiveValue) return v.toString();
        if (v instanceof StringReference s) return quote(s.value());
        if (v instanceof ArrayReference a) {
            List<Object> l = new ArrayList<>(); int n = 0;
            for (Value x : a.getValues()) { if (n++ >= 12) break; l.add(show(x, false)); }
            return l;
        }
        ObjectReference o = (ObjectReference) v; ReferenceType t = o.referenceType();
        if (t.name().contains("$$Lambda")) return "→ lambda";
        ClassType ct = (ClassType) t;
        for (ClassType c = ct; c != null; c = c.superclass())
            if (c.name().equals("java.lang.Enum")) return ((StringReference) o.getValue(t.fieldByName("name") != null ? c.fieldByName("name") : c.fieldByName("name"))).value();
        if (mine(t)) {
            boolean stub = false;
            for (ClassType c = ct; c != null; c = c.superclass()) if (Set.of("java.lang.Throwable", "java.lang.Thread", "java.awt.Component").contains(c.name())) stub = true;
            if (stub) return "→ " + simple(t);
            shown.put(o.uniqueID(), o);
            return "→ " + names.computeIfAbsent(o.uniqueID(), k -> {
                String b = simple(t); if (b.matches(".*\\$\\d+")) b = "nameless";
                String base = b; int n = 1; while (names.containsValue(base + " " + n)) n++;
                return base + " " + n;
            });
        }
        for (ClassType c = ct; c != null; c = c.superclass()) {
            if (c.name().equals("java.lang.Throwable")) return "→ " + simple(t);
            if (c.name().equals("java.lang.Thread")) return "→ Thread";
        }
        String s = call(o);
        if (s == null || s.matches("(?s)[\\w.$\\[;]+@[0-9a-f]+.*") || s.contains("[wrapped") || s.contains("[Position")) {
            String n = simple(t);
            if (t.name().startsWith("java.util.stream")) n = "Stream";
            if (t.name().contains("Itr") || t.name().contains("Iterator")) n = "Iterator";
            return "→ " + n.replaceAll("\\$\\d+$", "");
        }
        s = s.replace("\n", "\\n");
        if (Set.of("StringBuilder", "StringBuffer").contains(simple(t))) return quote(s);
        return s.length() > 64 ? s.substring(0, 64) + "…" : s;
    }
    static String json(Object o) {
        if (o instanceof List<?> l) { StringBuilder b = new StringBuilder("[\"[]\""); for (Object x : l) b.append(',').append(json(x)); return b.append(']').toString(); }
        return esc((String) o);
    }
    static String flat(Object o) {
        if (o instanceof List<?> l) { StringJoiner j = new StringJoiner(", ", "[", "]"); for (Object x : l) j.add(flat(x)); return j.toString(); }
        return (String) o;
    }
    static String picture(ThreadReference t, List<ReferenceType> types) throws Exception {
        List<String> fr = new ArrayList<>(); shown.clear();
        StringJoiner g = new StringJoiner(",");
        for (ReferenceType rt : types) {
            if (!rt.isPrepared() || !(rt instanceof ClassType)) continue;
            for (Field f : rt.fields())
                if (f.isStatic() && !f.isSynthetic() && !f.isEnumConstant() && !f.name().contains("$") && !(f.isFinal() && rt.getValue(f) instanceof PrimitiveValue) && rt.isInitialized())
                    g.add("[" + esc((types.size() > 1 && !src.equals(simple(rt) + ".java") ? simple(rt) + "." : "") + f.name()) + "," + json(show(rt.getValue(f), true)) + "]");
        }
        if (g.length() > 0) fr.add("[\"global\",[" + g + "]]");
        int n = t.frameCount();
        for (int i = n - 1; i >= 0; i--) {
            StackFrame f = t.frame(i); Location l = f.location();
            if (!mine(l.declaringType()) || l.method().isBridge()) continue;
            String nm = l.method().name(), cls = simple(l.declaringType());
            nm = nm.equals("<init>") ? "new " + (cls.contains("$") ? "nameless" : cls) : nm.equals("<clinit>") ? cls + " static" : nm.startsWith("lambda$") ? "lambda" : nm;
            StringJoiner vs = new StringJoiner(",");
            List<Object[]> vars = new ArrayList<>();
            if (f.thisObject() != null && !f.thisObject().referenceType().name().contains("$$Lambda")) vars.add(new Object[]{"this", f.thisObject()});
            try { List<LocalVariable> lv = new ArrayList<>(f.visibleVariables()); Collections.sort(lv); for (LocalVariable v : lv) if (!(nm.equals("main") && v.name().equals("args") && ((ArrayReference) f.getValue(v)).length() == 0)) vars.add(new Object[]{v.name(), f.getValue(v)}); } catch (AbsentInformationException e) { }
            for (Object[] v : vars) vs.add("[" + esc((String) v[0]) + "," + json(show((Value) v[1], true)) + "]");
            fr.add("[" + esc(nm + "()") + ",[" + vs + "]]");
        }
        StringJoiner h = new StringJoiner(","); Set<Long> done = new HashSet<>(); boolean more = true;
        while (more && done.size() < 9) {
            more = false;
            for (ObjectReference o : new ArrayList<>(shown.values())) {
                if (!done.add(o.uniqueID())) continue;
                more = true; StringJoiner fs = new StringJoiner(", ", "{", "}");
                List<Field> all = new ArrayList<>(o.referenceType().visibleFields());
                for (Field x : all) if (!x.isStatic() && !x.name().startsWith("this$") && mine(x.declaringType())) fs.add(x.name() + "=" + flat(show(o.getValue(x), false)));
                h.add("[" + esc(names.get(o.uniqueID())) + "," + esc(fs.toString()) + "]");
            }
        }
        if (h.length() > 0) fr.add("[\"heap\",[" + h + "]]");
        return "[" + String.join(",", fr) + "]";
    }
    public static void main(String[] a) throws Exception {
        String cp = a[0], cls = a[1]; src = a[2]; int limit = Integer.parseInt(a[3]); Path json = Path.of(a[4]);
        ListeningConnector lc = null;
        for (ListeningConnector c : Bootstrap.virtualMachineManager().listeningConnectors()) if (c.transport().name().equals("dt_socket")) lc = c;
        Map<String, Connector.Argument> ca = lc.defaultArguments(); ca.get("localAddress").setValue("127.0.0.1"); ca.get("port").setValue("0");
        String at = lc.startListening(ca);
        List<String> cmd = new ArrayList<>(List.of("java", "-agentlib:jdwp=transport=dt_socket,server=n,suspend=y,address=" + at, "-cp", cp, "-Duser.language=en", "-Duser.country=US", "-Dstdout.encoding=UTF-8", "-Dfile.encoding=UTF-8"));
        List<String> rest = new ArrayList<>(List.of(a).subList(6, a.length));
        for (Iterator<String> i = rest.iterator(); i.hasNext(); ) { String x = i.next(); if (x.startsWith("-J")) { cmd.add(x.substring(2)); i.remove(); } }
        cmd.add(cls); cmd.addAll(rest);
        ProcessBuilder pb = new ProcessBuilder(cmd); File out = new File(cp, ".out"); pb.redirectErrorStream(true).redirectOutput(out).redirectInput(new File(a[5])).directory(new File(cp));
        pb.environment().remove("JAVA_TOOL_OPTIONS"); pb.environment().remove("_JAVA_OPTIONS");
        Process p = pb.start(); vm = lc.accept(ca);
        EventRequestManager rm = vm.eventRequestManager();
        ClassPrepareRequest cr = rm.createClassPrepareRequest(); cr.addClassFilter(cls); cr.enable();
        List<String> steps = new ArrayList<>(); boolean end = false; StepRequest st = null; long t0 = System.currentTimeMillis();
        loop:
        while (true) {
            EventSet es = vm.eventQueue().remove(20000);
            if (es == null) { System.err.println("stuck"); break; }
            for (Event e : es) {
                if (e instanceof VMDisconnectEvent || e instanceof VMDeathEvent) { end = true; break loop; }
                if (e instanceof ClassPrepareEvent c) {
                    Method m = c.referenceType().methodsByName("main").get(0);
                    BreakpointRequest b = rm.createBreakpointRequest(m.location()); b.enable(); cr.disable();
                }
                if (e instanceof BreakpointEvent || e instanceof StepEvent) {
                    LocatableEvent le = (LocatableEvent) e; main = le.thread();
                    if (st == null) {
                        e.request().disable();
                        st = rm.createStepRequest(main, StepRequest.STEP_LINE, StepRequest.STEP_INTO);
                        for (String x : List.of("java.*", "javax.*", "jdk.*", "sun.*", "com.sun.*")) st.addClassExclusionFilter(x);
                        st.setSuspendPolicy(EventRequest.SUSPEND_ALL); st.enable();
                    }
                    ReferenceType rt = le.location().declaringType();
                    if (!mine(rt) || le.location().lineNumber() < 1) continue;
                    st.disable();
                    List<ReferenceType> types = new ArrayList<>(); for (ReferenceType x : vm.allClasses()) if (mine(x)) types.add(x);
                    types.sort(Comparator.comparing(ReferenceType::name));
                    String s = "{\"l\":" + le.location().lineNumber() + ",\"f\":" + picture(main, types) + ",\"o\":" + esc(Files.readString(out.toPath())) + "}";
                    if (steps.isEmpty() || !steps.get(steps.size() - 1).equals(s)) steps.add(s);
                    if (steps.size() >= limit) break loop;
                    st.enable();
                }
            }
            es.resume();
        }
        p.destroyForcibly();
        Files.writeString(json, "{\"steps\":[" + String.join(",", steps) + "],\"end\":" + end + "}");
        System.exit(0);
    }
}
