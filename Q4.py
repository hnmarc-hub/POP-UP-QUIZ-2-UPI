salary = float(input("Salary: "))
Experience = int(input("Year: "))
if Experience >= 10:
    salary = salary + (0.2*salary)
    print(f"The bonus Value {salary}")
elif 9 >= Experience >= 5:
    salary = salary + (0.1*salary)
    print(f"The bonus Value {salary}")
elif Experience < 5:
    salary = salary + (0.05*salary)
    print(f"The bonus Value {salary}")
else:
    print(f"invalid input")