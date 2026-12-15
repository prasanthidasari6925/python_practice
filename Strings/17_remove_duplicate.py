#remove duplicate characters
string=input("Enter the word:")
word=string.lower()
not_duplicate=""
for i in word:
    if i not in not_duplicate:
        not_duplicate+=i
print(not_duplicate)
