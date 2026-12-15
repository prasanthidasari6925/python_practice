#Anagrams
str1=input()
str2=input()

list1=list(str1)
list2=list(str2)

if len(list1)!=len(list2):
    is_anagram=False
else:
    is_anagram=True
    for i in list1:
        if i in list2:
            list2.remove(i)
        else:
            is_anagram=False
            break
if is_anagram and len(list2)==0:
    print(f"{str1} and {str2} are anagrams")
else:
    print(f"{str1} and {str2} are not anagrams")
