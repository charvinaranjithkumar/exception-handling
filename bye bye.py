valid=False
while not valid:
    try:
        n=int(input("Enter a number of your choice: "))
        #enter an even number
        while n%2==0:
            print("BYE")
            valid=True
    except:
        print("Invalid")