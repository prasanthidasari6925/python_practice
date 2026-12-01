#Find all duplicate elements with sortig
num=list(map(int,input("Enter the list").split()))
num.sort()
duplicate_elements=[]
for i in range(len(num)):
    if num[i]==num[i-1]:
        if num[i] not in duplicate_elements:
            duplicate_elements.append(num[i])
print(duplicate_elements)