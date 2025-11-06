n=int(input("Enter the no of elements: "))
list=[]
for i in range(n):
    num=int(input("Enter the elements "))
    if num <100:
      list.append(num)
    else:
      list.append('over')
print(list)
