'''
Next Challenge

You're ready for Question 10, which combines everything you've learned so far.

🧮 Calculator with Exception Handling

Requirements:

========== CALCULATOR ==========

1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit

Your program should:

✅ Keep running until the user chooses Exit.
✅ Ask for two numbers.
✅ Perform the selected operation.
✅ Handle invalid number input.
✅ Handle division by zero.
✅ Handle invalid menu choices.
✅ Never crash.
'''

def menu():     
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit") 
    
def get_numbers():
    a = int(input("Enter 1st Number: "))
    b = int(input("Enter 2nd Number: "))
    return a, b
def add(a, b):     
    return a+b
    
def subtract(a, b):     
    return a-b 
    
def multiply(a, b):     
    return a*b
    
def divide(a, b):     
    return a/b
       


while True:
    try:
        print("\n========== CALCULATOR ==========")
        menu()
        choice = int(input("Enter your choice (1/2/3/4/5): "))
       
        if choice == 1:
            a,b  = get_numbers()
            print(add(a,b))
            
        elif choice == 2:
            a,b  = get_numbers()
            print(subtract(a,b))
        elif choice == 3:
            a,b  = get_numbers()
            print(multiply(a,b))

        elif choice == 4:
            a,b  = get_numbers()
            print(divide(a,b))
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid Menu choice")
    except ValueError:
        print("Invalid Input")
    except ZeroDivisionError:
        print("Cannot Divide by Zero")
    
       
      

