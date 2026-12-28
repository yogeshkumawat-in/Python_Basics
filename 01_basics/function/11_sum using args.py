'''def sum_all(*args):
    return sum(args)
print("The sum of the numbes is :",sum_all(2,24432,445,66544,6456,56,54))'''

#No error when writing a different parameter rather than a args 
'''def sum_all(*chai):
    return sum(chai)
print("The sum of the numbes is :",sum_all(2,24432,445,66544,6456,56,54))'''
'''def sum_all(*args):
    print(*args)
    return sum(args)
print("The sum of the numbes is :",sum_all(2,24432,445,66544,6456,56,54))'''

'''def sum_all(*args):
    print(args)
    return sum(args)
print("The sum of the numbes is :",sum_all(2,24432,445,66544,6456,56,54))'''
#### We can handle and we can multiply some constnat to the args 
def sum_all(*args):
    print(args)
    for i in args:
        print(i*3)
    return sum(args)
print("The sum is :",sum_all(1,2,3,4,5,6,7))