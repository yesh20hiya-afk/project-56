print("welcome to yesh's store! your total is 2.50 $")
a = int(input("Please enter amount here: "))

change= a-2.50

if a == 2.50:
    print("thank you for coming in our store")
    
elif a < 2.50:
    print("please try again")
    
elif a > 2.50:
    print("your change is here:", change,"$")

    
