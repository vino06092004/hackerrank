a=int(input())
b=0
print(0,end=" ")
l=list(map(int,input().split()))
for i in range(len(l)-1):
    b=b+l[i]
    print(b,end=" ")