#program to chech max height of 3 members
a=float(input("enter the first person height:" ))
b=float(input("enter the second person height:"))
c=float(input("enter third person height:"))
if a>b and a>c:
    print(a," is tall than",b,"and",c)
elif b>a and b>c:
    print(b," is tall than ",a,"and",c)
else:
    print(c," is tall than",a,"and",b)