L=['abc','xyz','aba','1221',"aabba"]
c=0
for i in L:
    if len(i) >=2:
        if  i[0] == i[-1]:
            c+=1
print(c)