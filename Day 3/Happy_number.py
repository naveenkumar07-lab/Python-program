a=19
s=0
while True:
    temp=a%10
    s+=temp**2
    a//=10
    if a==0:
        if s==1:
            print(True)
            break
        elif s<10:
            print(False)
            break
        else:
            a=s
            s=0