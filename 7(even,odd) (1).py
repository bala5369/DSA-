#code to print even and odd numbers using while and if
n=int(input("enter qa value for range:"))
l=1

while l<=n:
    if (l%2==1):
        print(l,end=",")
    elif(l%2==0):
        print(l,end="," )
    l+=1