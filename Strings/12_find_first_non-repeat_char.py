#find first non-repeating character
in_str=input("Enter the string:")
found_ch=None
for i in range(len(in_str.lower())):
    is_repeat=False
    for j in range(len(in_str.lower())):
        if i!=j and in_str[i]==in_str[j]:
            is_repeat=True
            break
    if not is_repeat:
        found_ch=in_str[i]
        break
if found_ch:
    print(f"First non-repeating character is:{found_ch}")
else:
    print("All characters repeat or string is empty.")