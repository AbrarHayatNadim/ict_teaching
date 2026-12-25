class Item {
    private int price;                  // even private things
    String note = "from Item";

    Item(int price) {
        this.price = price;
    }

    int getPrice() {
        return price;
    }
}

class Book extends Item {
    int pages;
    String note = "from Book";          // covers the other note

    Book(int price, int pages) {
        super(price);                   // the parent's part first
        this.pages = pages;
    }

    String notes() {
        return note + ", " + super.note;
    }
}

public class SuperCall {
    public static void main(String[] args) {
        Book b = new Book(300, 120);
        System.out.println(b.getPrice() + " " + b.pages);
        System.out.println(b.notes());
    }
}
