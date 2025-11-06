a=int(input("Enter number of elements"))
num_list=[]
for i in range(a):
    x=int(input("Enter element"))
    if x <100:
     num_list.append(x)
    else:
      num_list.append('over')
print(num_list)