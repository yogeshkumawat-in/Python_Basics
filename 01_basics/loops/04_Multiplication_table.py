n = int(input("Enter the number for table"))
for i in range(1,11):
    if i == 5:
        continue
    print(n,'x',i,"=",n*i)