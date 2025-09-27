a=input()
b=sorted(a)
c=0
for i in range(len(b)-1):
    if b[i]==b[i+1]:
        c=c+1
if(c==0):
    print("ISOGRAM")
else:
    print("NOT ISOGRAM")