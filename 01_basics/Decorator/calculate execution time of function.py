#Decorator is like a toll booth from where a function necessarily goes
import time 

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"{func.__name__} ran in {end-start} Secs !")
        return result
    return wrapper

@timer
def example_function(n):
    time.sleep(n)

example_function(2)