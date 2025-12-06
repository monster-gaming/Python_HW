from cmath import sqrt
a=eval(input("Enter the value of a: "))
b=eval(input("Enter the value of b: "))
c=eval(input("Enter the value of c: "))
d=sqrt(b**2-4*a*c)
x1=(-b+d)/(2*a)
x2=(-b-d)/(2*a)
print("The roots are: x1=", x1, " and x2=", x2)