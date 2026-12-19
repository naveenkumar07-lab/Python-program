a="listen"
b="silent"
sml="abcdefghijklmnopqrstuvwxyz"
aa=[]
bb=[]
if(len(a)==len(b)):
    for i in range(len(a)):
        for j in range(len(sml)):
            if a[i]==sml[j]:
                aa.append(i)
            if b[i]==sml[j]:
                bb.append(j)
    if (sorted(aa)==sorted(bb)):
        print("Anagram")
    else:
        print("Not an Anagram")
else:
    print("Not an Anagram")