#code to print sum of n  natural numbers
n=int(input("enter qa value for range:"))
l=1
sum=0
while l<=n:
    sum+=l
    print(l,end=",")
    l+=1
print("\nsum is:",sum)