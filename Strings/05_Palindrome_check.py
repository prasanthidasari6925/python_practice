#Palindrome check
in_str=input("Enter the Word:")
temp=in_str
rev_str=""
for i in in_str:
    rev_str=i+rev_str
if temp==rev_str:
    print(f"{temp} is a palindrome")
else:
    print(f"{temp} is not a palindrome")