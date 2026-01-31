#code to print sum of even and odd numbers using while and if
n=int(input("enter qa value for range:"))
l=1
even=[]
odd=[]
s1=0
s2=0
while l<=n:
    if (l%2==1):
        even.append(l)
        s1+=l
    elif(l%2==0):
        odd.append(l)
        s2+=l
    l+=1
print("even numbers:",even)
print("odd numbers:",odd)
print("\nsum of even numbers:",s1)
print("\nsum of odd numbers:",s2)