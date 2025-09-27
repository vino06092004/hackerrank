a=input()
b=""
for i in a:
    if i.isdigit():
        b=b+i
if(b==""):
    print("0")
else:
    print(b)