num1 = int(input("Enter a number:  "))
num2 = int(input("Enter a second number:  "))

if num1 == 0 or num2 == 0:
    print("Error: can't preform on zeros")

choice = input("Enter the operation you want to perform: a. add b. subtract c. multiply d. divide:  ")


if choice == "a":
    print(num1 + num2)
    
elif choice == "b":
    print(num1 - num2)
    
elif choice == "c":
    print(num1 * num2)
    
elif choice == "d":
    print(num1 / num2)
    
else:
    print("Invalid choice")