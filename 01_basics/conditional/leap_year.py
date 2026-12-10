Check = int(input("Enter the year to check for "))

if Check%400 == 0 or Check%4 == 0 and Check%100!=0:
    print(" leap year")
else:
    print("Not a leap year")
