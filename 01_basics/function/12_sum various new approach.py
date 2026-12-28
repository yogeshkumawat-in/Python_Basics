def sum_all():
    total = 0
    print("Enter the number one by one and type done when finished ")

    while True:
        num = input("Enter the number")
        if num.lower() == 'done':
            break
        total+=float(num)

    return total
    
print("Total sum",sum_all())

### Corrected Code (Keeping your list approach)

'''def sum_all():
    total = 0
    print("Enter numbers one by one (type 'done' when finished):")
    
    while True:
        user_input = input("Enter number: ")
        if user_input.lower() == 'done':
            break
        total += float(user_input)  # Adds each given input to the total
        
    return total

print("Total sum:", sum_all())'''