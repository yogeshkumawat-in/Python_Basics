# getter pathway to access the brand which was encapsulated ####
####### If we add doule underscores to the attribute then it becomes private and calss---
#can access but any object outside the class is unable to access it 
##get_brand ki jagha chai_brand bhi likhege toh accessible toh hoga class but seedhe seedhe--
#likhana hai n convention break kyu karna hai fokat me error nhi aayega but samjhane k liye get right hai 



class Car:
    def __init__(self,brand,model):
        self.__brand = brand
        self.model = model

    def get_brand(self):
        return self.__brand + " !" 

    def full_name(self): 
        return f"{self.__brand}{self.model}"


class Electric_car(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size
my_tesla = Electric_car("Tesla"," model S","85kwh")
print(my_tesla.full_name())
'''print(my_tesla.battery_size)
print(my_tesla.brand)
print(my_tesla.model)'''
print(my_tesla.__brand)