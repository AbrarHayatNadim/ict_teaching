# Convert feet to metres or metres to feet (1 metre = 3.28 feet)
print("1: feet to metres   2: metres to feet")
choice = int(input("Enter your choice: "))
if choice == 1:
    feet = float(input("Enter feet: "))
    print("Metres:", round(feet / 3.28, 3))
else:
    metres = float(input("Enter metres: "))
    print("Feet:", round(metres * 3.28, 3))
