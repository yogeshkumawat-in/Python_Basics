'''l = []
def even_generator():
     n = int(input("Enter the limit of the array :"))
     
     for i in range(1,n+1):
        
        if i%2==0:
            l.append(i)
        else:
             continue
       
even_generator()
print(l)'''


###this program is okkk but we dont want output in list format so this is not accepted 
#### here we use yield instead of return as yield remembers the value 
# "return" Terminates the function completely and exits.	"yields" Pauses the function, saving its state.
limit = int(input("Enter the limit of the function : "))
def even_generator(limit):
    for i in range(2,limit + 1,2):
        yield i

for num in even_generator(limit):
    print(num)