import java.util.*;

public class Maps {
    public static void main(String[] args) {
        Map<String, Integer> price = new HashMap<>();
        price.put("rice", 60);
        price.put("oil", 180);
        price.put("oil", 190);                  // replaced
        System.out.println(price.get("oil") + " " + price.get("gold"));
        System.out.println(price.getOrDefault("gold", 0));

        Map<String, Integer> count = new TreeMap<>();
        for (String w : "tea rice tea oil tea".split(" "))
            count.merge(w, 1, Integer::sum);    // count the words
        for (Map.Entry<String, Integer> e : count.entrySet())
            System.out.println(e.getKey() + " " + e.getValue());
        System.out.println(count.keySet() + " " + count.containsKey("tea"));
    }
}
