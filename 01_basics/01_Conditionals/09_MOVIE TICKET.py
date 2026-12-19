# this program is for movie ticket 
Name = input("Enter th name of the user :")
Day = input("Enter the movie day :")
Age  = int(input("Enter the age of the user :"))
if Day =="wednesday":
    print("Special discount for today of 2$")
    if Age <18 :
        print("Your ticket price is 6$ after a discount of 2$")
    elif Age>=18:
        print("Your ticket price is 10$ after a discount of 2$")
else:
    if Day != "wednesday":
        if Age < 18:
            print("Your ticket price is 8$")
        elif Age >=19:
            print("  Your ticket price is 12$  ")

    

