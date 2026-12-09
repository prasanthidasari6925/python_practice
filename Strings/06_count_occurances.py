#count occurances of an element 1
in_str=input("Enter the word:")
count_letter=input("Enter what you want to search:")
count=0
for i in range(len(in_str)):
    if count_letter==in_str[i]:
        count+=1
    i+=1
if count<=1:
    print(f"Number of {count_letter}'s in {in_str} is: {count}")
else:
    print(f"Number of {count_letter}'s in {in_str} are: {count}")