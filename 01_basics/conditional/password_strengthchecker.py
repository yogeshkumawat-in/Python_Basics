password = input("Enter the password")
length = len(password)
if length<= 6:
    print("Your password is weak ")
elif 6<length<=10:
    print("your password is weak")
elif length>10:
    print("your password is strong")
print("****Thank you user**** ")