class House {                       // the plan
    String color;
    int rooms;
}

public class Houses {
    public static void main(String[] args) {
        House mine = new House();       // a real house
        mine.color = "red";
        mine.rooms = 3;

        House yours = new House();      // another one
        yours.color = "blue";
        yours.rooms = 5;

        yours.rooms++;
        System.out.println(mine.color + ": " + mine.rooms);
        System.out.println(yours.color + ": " + yours.rooms);
    }
}
