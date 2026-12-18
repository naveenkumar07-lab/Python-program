a=[1,5,3]
b={3,1}
c={5,7}
count=0
for i in a:
    if i in b:
        count+=1
    if i in c:
        count-=1
print(count)