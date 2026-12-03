#Linear search
num=list(map(int,input().split()))
target_num=int(input())
found=False
for i in range(len(num)):
    if target_num==num[i]:
        found=True
        break
if found:
     print(f"Element {target_num} found at position {i}")
else:
    print("element not found in the list")