#code to count consonents and vowels using traversal 
s=input("enter string:")
ch='aeiouAEIOU'#or s.lower()
cv=0
cc=0
for chars in s:
    if s.isalpha():
        if chars in ch:
            cv+=1
        else:
            cc+=1
else:
    print("enter only alphabets")
print("vowels count:",cv)
print("consonents count:",cc)