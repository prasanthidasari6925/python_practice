#Finding largest character alphabetically
in_str=input("Enter the string:")
lar_ch=in_str[0]
for i in range(len(in_str)):
    if in_str[i]>lar_ch:
        lar_ch=in_str[i]
print(f"Largest character alphabetically is: {lar_ch}")