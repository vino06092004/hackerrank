a=int(input())
c=0
d=0
l=list(map(int,input().split()))
for i in l:
    if (i%2==0):
        c=c+1
    else:
        d=d+1
print("Odd =",d)
print("Even=",c)