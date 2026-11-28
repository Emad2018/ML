import math

#   expressions using all arithmetic operators
x = 2
y = 4
z = 5
adding = x + y
sub = z - x
div = z / x
int_div = z // x
mod = z % x
pow = z**x

arithm_str = f"""
x : {x} , y : {y} , z :{z}
x + y : {adding}
z - x : {sub}
z / x : {div}
z // x: {int_div}
z % x : {mod}
z ** x: {pow}
"""

operator_str = f"""
x + y * z + x : {x + y * z + x}
(x + y) * z + x:{(x + y) * z + x} 
x + y * (z + x) : {x + y * (z + x)}
"""
print(arithm_str)
print(operator_str)

# calculate the area and circumference of a circle

circle_radius = float(input("Enter the Cir. radius\n"))
circle_circumference = 2.0 * math.pi * circle_radius
circle_area = math.pi * math.pow(circle_radius, 2)

print(
    f"for radius : {circle_radius} circumference = {circle_circumference} and Area = {circle_area}"
)
