#Count vowels in a string
str_name=input()
vowels="aeiou"
count=0
for i in str_name:
    if i in vowels:
        count+=1
print(count)
