#reversing a string using loops
str_name=input("Enter String: ")
rev_str=""
for i in str_name:
    rev_str=i+rev_str
print(rev_str)