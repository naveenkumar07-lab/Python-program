a="Technology"
vowel="aeiouAEIOU"
c=0
v=0
for i in a:
    if i in vowel:
        v+=1
    else:
        c+1
print("Vowels",v)
print("Consonants",c)