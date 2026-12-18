n=int(input("Enter the n: "))
a=set()
for i in range(n):
    x=int(input("Enter the number: "))
    a.add(x)
print(a)
missing_num=set()
for i in range(1,n+1):
    if i not in a:
        missing_num.add(i)
print(missing_num)