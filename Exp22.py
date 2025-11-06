def lst(n):
   list1=[]
   sum=0
   for i in range(n):
      num=int(input("Enter the number"))
      list1.append(num)
   print(list1)
   for i in list1:
      sum=sum+i
   print(sum)
n=int(input("Enter the limit"))
lst(n)

