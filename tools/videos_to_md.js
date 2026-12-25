// Write the caption script of every lesson video in a chapter's videos.js to Markdown.
// usage: node tools/videos_to_md.js <videos.js> <out.md> "<chapter title>"
const fs = require("fs"), vm = require("vm");
const [src, out, title] = process.argv.slice(2);
const ctx = { window: {} }; vm.runInNewContext(fs.readFileSync(src, "utf8"), ctx);
const stub = new Proxy({}, { get: () => () => ({}) }), row = () => [];
const h = new Proxy({}, { get: (_, k) => k === "row" ? row : () => ({}) });
const strip = s => s.replace(/<[^>]+>/g, m => (m === "<b>" || m === "</b>") ? "**" : "");
let md = `# ${title}: lesson video scripts\n\nEach topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.\n`;
let n = 0;
for (const [key, fn] of Object.entries(ctx.window.VIDEOS)) {
  const v = typeof fn === "function" ? fn(h) : fn;
  md += `\n## ${++n}. ${v.title}\n\n`;
  v.scenes.forEach((s, i) => {
    md += `${i + 1}. ${strip(s.cap)}\n`;
    if (s.ask) md += `   - **Your turn:** ${s.ask.q} (${s.ask.opts.join(" / ")}). Answer: **${s.ask.opts[s.ask.a]}**. ${s.ask.why || ""}\n`;
  });
}
fs.writeFileSync(out, md); console.log("videos:", n, "->", out);
