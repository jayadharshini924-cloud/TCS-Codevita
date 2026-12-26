print("ELECTRICITY BILL CALCULATOR")

units = int(input("Enter electricity units consumed: "))

if units < 0:
    print("Invalid unit consumption")
elif units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
else:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5

if units >= 0:
    print("Electricity units:", units)
    print("Total electricity bill: Rs.", bill)

print("Exercise 2 Completed!")