n = int(input("Enter the number"))
no_even = 0

for i in range(1, n+1):
    if i%2 == 0:
        no_even += 1

print("NO of even number is ",no_even)