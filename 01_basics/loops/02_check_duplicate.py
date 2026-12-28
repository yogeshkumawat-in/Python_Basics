list = ["apple","orange","banana","kiwi","orange"]
duplicate_count = 0
for char in list:
    if list.count(char)>1:
        duplicate_count = 1 
        print(char)
        print(duplicate_count,"Duplicate")
        break
