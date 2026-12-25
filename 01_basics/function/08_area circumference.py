import math
R = int(input("Enter the radius of the circle :")) 
def Solve(R):
    A = math.pi*R**2
    C = 2*math.pi*R
    return A , C
A,C = Solve(R)
print("Area :",round(A,4),"Circumference :",round(C,2))
