# 1-misol
a = int(input("a ni kiriting: "))
b = int(input("b ni kiriting: "))
h = int(input("h ni kiriting: "))
s = (a+b)*h//2
print("mana sizning javobingiz: ",s)

# 2-misol
import math
r = int(input("radiusni kiriting: "))
h = int(input("balantlikni kiriting kiriting: "))
v = 1/3*math.pi*r**2*h
print("mana javobi: ",v)

# 3-misol
s = int(input("masofani kiriting: "))
v = int(input("tezlikni kiriting: "))
t = s/v
print("mana sizning javobingiz: ",t)

# 4-misol
import math
h = int(input("balandlikni kiriting"))
g = 9.8
t = math.sqrt(2 * h / g)
print("mana savol javobi: ",t)

# 5-misol
yil = int(input("yilni kiriting :"))
litr = 31536*yil
print("javob :",litr,"litr suv oqadi")