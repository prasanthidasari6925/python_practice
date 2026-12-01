#separating even odd
num=list(map(int,input("Enter the list").split()))
num.sort()
odd_list=[]
separated_list=[]
for i in range(len(num)):
    if num[i]%2==0:
        separated_list.append(num[i])
    else:
        odd_list.append(num[i])
separated_list.extend(odd_list)
print(separated_list)