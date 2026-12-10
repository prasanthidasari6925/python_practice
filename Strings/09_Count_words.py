#Count words in a sentence correct version
in_sent=input("Enter the sentence:")
if in_sent.strip==" ":
    count=0
else:
    count=1
    for i in range(len(in_sent)-1):
        if in_sent[i]==" " and in_sent[i+1]!=" ":
            count+=1
print(count)