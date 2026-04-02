Menu = input("Enter Number from 1 to 4: ")
match Menu:
    case "1":
        print("Check Balance")
    case "2":
        print("Deposit Money")
    case "3":
        print("withdraw money")
    case "4":
        print("Exit")
    case _:
        print("you entered an invalid input!")