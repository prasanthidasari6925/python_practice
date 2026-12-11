#count vowels and consonants
vowels=["a","e","i","o","u"]
in_str=input("Enter the word or sentence:")
vow_count=0
cons_count=0
for i in in_str.lower():
    if i.isalpha():
        if i in vowels:
            vow_count+=1
        else:
            cons_count+=1
print(f"Number vowels are: {vow_count}")
print(f"Number of consonants are:{cons_count}")