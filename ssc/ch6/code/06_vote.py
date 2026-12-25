# A citizen of Bangladesh can vote at 18 or older
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible yet; wait", 18 - age, "more year(s)")
