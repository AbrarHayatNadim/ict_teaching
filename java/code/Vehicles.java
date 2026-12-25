class Vehicle {
    int seats = 4;

    void drive() {
        System.out.println("driving with " + seats + " seats");
    }
}

class Bus extends Vehicle {
    int doors = 2;                      // only what is new

    void openDoors() {
        System.out.println(doors + " doors open");
    }
}

public class Vehicles {
    public static void main(String[] args) {
        Bus bus = new Bus();
        bus.seats = 40;                 // from the parent
        bus.drive();                    // from the parent
        bus.openDoors();                // its own

        Vehicle v = bus;                // a bus is a vehicle
        v.drive();
        // v.openDoors();               error: not every vehicle can
    }
}
