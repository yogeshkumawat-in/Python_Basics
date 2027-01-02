class Car:
    total_car = 0
    def __init__(self,brand,model):
        self.__brand = brand
        self.model = model
        Car.total_car +=1

    def get_brand(self):
        return self.__brand + " !" 

    def full_name(self): 
        return f"{self.__brand}{self.model}"
    def fuel_type(self):
        return "Petrol" or "Diesel"
    

class Electric_car(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric charge "


my_tesla = Electric_car("Tesla"," model S","85kwh")
#print(my_tesla.full_name())
'''print(my_tesla.battery_size)
print(my_tesla.brand)
print(my_tesla.model)'''
safari = Car("Tata","safari")
my_car1 = Car("Mercedees"," Gls 600d")
my_car2 = Car("BMW","M340i")
my_car3 = Car("Mahindra","XUV7XO")
print(my_tesla.fuel_type())
print(safari.fuel_type())
print(safari.total_car)#wrong practice dont do that 
print(Car.total_car)#right because it comes when the class executes or class is called 