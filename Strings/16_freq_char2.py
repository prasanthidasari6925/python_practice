#frequency of characters
word=input()
unique_ch=[]
counts=[]
for ch in word:
    is_present=False
    found_index=-1 
    for i in range(len(unique_ch)):
        if unique_ch[i]==ch:
            is_present=True
            found_index=i
            break
    if is_present:
        counts[found_index]+=1
    else:
        unique_ch.append(ch)
        counts.append(1)
for i in range(len(unique_ch)):
    print(f"'{unique_ch[i]}':{counts[i]}")
