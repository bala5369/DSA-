#code to perform array reversal by 2pointer appraoch and print the array
'''arr=list(map(int,input("enter numbers in list:").split()))
left=0
right=len(arr)-1
while left<right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print("Reversed array:",arr)'''

'''code to print positive numbers and strings as it is and negative numbers should replace with zero's'''
#code to consider str input from user and perform replacement for all negative strings with $/0
'''data=input("enter elements:").split()
for i in range(len(data)):
    if data[i].startswith('-'):
        data[i]='$'
print("updated list:",data)'''

#code to check the given number is palindrome or not using a 2pointer approach
a=input("enter elements:")
left=0
right=len(a)-1
is_palindrome=True
while left<right:
    if a[left]!=a[right]:
        is_palindrome=False
        break
    else:
        left+=1
        right-=1
if is_palindrome==True:
    print(a,"is palindrome")
else:
    print(a,"is not a palindrome")