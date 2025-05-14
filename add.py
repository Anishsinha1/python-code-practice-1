import math
print("*************without user input**************************")
radius=7.0
area =math.pi*radius**2
print (f"The radius of a circle is:{radius}")
print(f"The area of a circle is :{area}")
print("*************user input**************************")
radius= int(input("ENTER THE RADIUS OF CIRCLE"))
area =math.pi*radius**2
print (f"The radius of a circle is:{radius}")
print(f"The area of a circle is :{area}")