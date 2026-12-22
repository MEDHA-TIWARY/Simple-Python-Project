def calculator():
    print("Simple calculator")
    print("1. Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Floor Division")

    choice=input("Enter your choice(1-5):")
    a=int(input("Enter the first number:"))
    b=int(input("Enter the second number"))
    if choice =='1':
        print("Addition is:",a+b)
    elif choice =='2':
        print("Subtraction is:",a-b)
    elif choice == '3':
        print("Multiplication is:",a*b)
    elif choice == '4':
         if b != 0:
             print("Division is:",a/b)
         else:
             print("Error cannot divided by zero")
    elif choice == '5':
             if b != 0:
                 print("Floor Division is:",a//b)
             else:
                 print("Error cannot divided by zero")         
    else:
        print("Invalid choice")
calculator()                     
             


