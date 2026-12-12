#13 check whether the 2 strings are anagrams
in_str1=input("Enter the word 1:")
in_str2=input("Enter the word 2:")
clean_str1=in_str1.replace(" ","").lower()
clean_str2=in_str2.replace(" ","").lower()
if len(clean_str1)==len(clean_str2):
    if sorted(clean_str1)==sorted(clean_str2):
        print(f"{in_str1} and {in_str2} are anagrams")
    else:
        print(f"{in_str1} and {in_str2} are not anagrams")
else:
# if len(clean_str1)!=len(clean_str2):
    print(f"{in_str1} and {in_str2} are not anagrams.")
