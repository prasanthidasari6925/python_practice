#Binary search
num=list(map(int,input().split()))
num.sort()
target_num=int(input())
start=0
end=len(num)-1
found=False
while start<=end:
    mid=(start+end)/2
    if target_num==num[mid]:
        found=True
        break
    elif target_num<num[mid]:
        end=mid-1
    elif target_num>num[mid]:
        start=mid+1
if found==True:
    print(f"{target_num} found")
else:
    print(f"{target_num} not found")