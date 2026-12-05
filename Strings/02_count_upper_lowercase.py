#count uppercase and lowercase
str_name=input()
upper_count=0
lower_count=0
for i in str_name:
    if i.isupper():
        upper_count+=1
    if i.islower():
        lower_count+=1
print(f"Upper Case letters are: {upper_count}")
print(f"lower_case letterrs are: {lower_count}")