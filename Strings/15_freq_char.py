#15 Frequency of every character in a word
word=input("Enter the word:")
freq_count=[]
in_word=word.lower()
for i in in_word:
    found=False
    for j in freq_count:
        if j[0]==i:
            j[1]+=1
            found=True
            break
    if not found:
        freq_count.append([i,1])
print(freq_count)
