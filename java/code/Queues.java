import java.util.*;

public class Queues {
    public static void main(String[] args) {
        Queue<String> line = new ArrayDeque<>();
        line.offer("cough");
        line.offer("fever");
        System.out.println(line.peek() + " " + line.poll() + " " + line.size());

        PriorityQueue<Integer> urgent = new PriorityQueue<>(List.of(3, 1, 2));
        while (!urgent.isEmpty())
            System.out.print(urgent.poll() + " ");
        System.out.println();

        Deque<String> pile = new ArrayDeque<>();    // as a stack
        pile.push("plate 1");
        pile.push("plate 2");
        System.out.println(pile.pop());
        System.out.println(line.poll() + " " + line.poll());
    }
}
