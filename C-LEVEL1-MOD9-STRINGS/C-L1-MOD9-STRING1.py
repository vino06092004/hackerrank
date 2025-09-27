a=input().replace(" ","")
b=input().replace(" ","")
if sorted(a)==sorted(b):
    print(a,"and",b,"are Anagrams.")
else:
    print(a,"and",b,"are Not Anagrams.")