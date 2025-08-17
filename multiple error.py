try:
    num1=int(input("Enter your first number: "))
    num2=int(input("Enter your second number: "))
    res=num1/num2
    print("The result of the division is: ",res)
    prin("The result of the division is: ",res2)
except ZeroDivisionError:
    print("Division by zero is not allowed!")
except ValueError:
    print("Please enter a numerical value!")
except NameError as a:
    print("The exception is: ",a)
except:
    print("Some error has occured!")
finally:
    print("I will excute no matter what happens!")