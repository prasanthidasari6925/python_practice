#separating even odd 2
num=list(map(int,input().split()))
start=0
end=len(num)-1
while start<end:
    if num[start]%2==0 and num[end]%2==0:
        start+=1
    elif num[start]%2!=0 and num[end]%2!=0:
        end-=1
    elif num[start]%2==0 and num[end]%2!=0:
        start+=1
        end-=1
    elif num[start]%2!=0 and num[end]%2==0:
        num[start],num[end]=num[end],num[start]
        start+=1
        end-=1
print(num)