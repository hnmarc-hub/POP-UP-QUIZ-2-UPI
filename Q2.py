Age = int(input("Enter Your age: "))
if 0 < Age < 18:
    print("Not Eligible to vote")
elif 18 <= Age <= 60:
    print("Eligible to vote")
elif Age > 60:
    print("Senior Citizen voter")
else:
    print("Invalid Input")