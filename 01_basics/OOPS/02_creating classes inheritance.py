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
    
    @staticmethod
    def general_description():#static use kar liya hai ab self likjhane ki jarurat nhi hai 
        return "Cars are means of transport and cool as well"
    
    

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
# my_car1 = Car("Mercedees"," Gls 600d")
# my_car2 = Car("BMW","M340i")
# my_car3 = Car("Mahindra","XUV7XO")
# print(my_tesla.fuel_type())
# print(safari.fuel_type())
# print(safari.total_car)#wrong practice dont do that 
# print(Car.total_car)#right because it comes when the class executes or class is called 
# print(my_car1.general_description())
# print(Car.general_description())
class Battery:
    def Battery_info(self):
        return "This is Battery info"
    
class Engine:
    def Engine_info(self):
        return "this is engine of the car"
class Electric(Battery,Engine,Car):
    def FULL_info(self,Battery,Engine):
        return f"{Battery}{Engine}"
my_tesla2 = Electric("Tesla","model s ")
print(my_tesla2.Battery_info())
print(my_tesla2.Engine_info())
print(Electric(Battery,Engine))
