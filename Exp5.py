n=int(input("Enter the limit"))
li=[]
c=0
for i in range(n):
    name=input("Enter the name")
    li.append(name)
for i in li:
    for j in i:
        if 'a' in j:
            c+=1
print(c)