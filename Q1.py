Grade = float(input("Enter Your Marks: "))
if Grade >= 80:
    print("Distinction")
elif 60 <= Grade <= 79:
    print("Credit")
elif 50 <= Grade <= 59:
    print("Pass")
else:
    print("Fail")