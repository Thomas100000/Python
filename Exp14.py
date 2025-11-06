col1=['black','white','blue','red']
col2=['blue','green','red']
print(col1)
print(col2)
for color in col1:
    if color not in col2:
            print(color)