#14 Toggle case manually
in_str=input("Enter the string:")
toggle_str=""
for i in in_str:
    if i.isupper():
        toggle_str+=chr(ord(i)+32)
    elif i.islower():
        toggle_str+=chr(ord(i)-32)
print(f"The toggled text is: {toggle_str}")
