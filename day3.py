print("TCS CODEVITA - DAY 3")
print("EVEN AND ODD NUMBER CHECKER")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an EVEN number")
else:
    print(number, "is an ODD number")

print("\nChecking another calculation...")

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

print("\nDay 3 Activity Completed!")