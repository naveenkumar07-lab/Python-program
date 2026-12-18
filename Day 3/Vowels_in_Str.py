s="Hello how are you"
vow=[]
for i in s:
    if i in "aeiouAEIOU":
        if i not in vow:
            vow.append(i)
print("vowels in the string:",vow)
