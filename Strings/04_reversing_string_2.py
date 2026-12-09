#reversing a string using loops 2
str_name=input("Enter String:")
rev_str=""
i=len(str_name)-1
while i>=0:
    rev_str+=str_name[i]
    i-=1;
print(rev_str)