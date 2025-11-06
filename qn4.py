col1=['green','red','blue','yellow']
col2=['red','green','violet','orange']
print(col1)
print(col2)
for i in col1:
    if i not in col2:
        print(i)