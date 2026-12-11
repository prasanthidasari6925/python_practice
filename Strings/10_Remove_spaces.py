#Removing spaces in a sentence
in_sent=input("Enter the sentence:")
fin_word=in_sent[0]
for i in range(1, len(in_sent)):
    if in_sent[i]!=" ":
        fin_word=fin_word+in_sent[i]
print(fin_word)