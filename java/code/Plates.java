class Stack {
    private int[] box = new int[3];
    private int top = -1;                   // empty

    void push(int x) {
        if (top == box.length - 1)
            System.out.println("full");
        else
            box[++top] = x;
    }

    int pop() {
        if (top < 0) {
            System.out.println("empty");
            return 0;
        }
        return box[top--];
    }
}

public class Plates {
    public static void main(String[] args) {
        Stack s = new Stack();
        s.push(10);
        s.push(20);
        System.out.println(s.pop());
        System.out.println(s.pop());
        s.pop();
    }
}
