n=int(input("enter the side of a square"))
s_area=lambda x:x*x
print("area of square is:",s_area(n))
l=int(input("enter the length of the rectangle"))
b=int(input("enter the breadth of the rectangle"))
r_area=lambda l,b:l*b
print("area of rectangle is:",r_area(l,b))
b=int(input("enter the base of a triangle"))
h=int(input("enter the height of triangle"))
t_area=lambda b,h:0.5*b*h
print("area of triangle is:",t_area(l,b))

