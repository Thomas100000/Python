def count(str):
   count=0
   for i in range(len(str)):
     if str[i]!= " ":
        count+=1
   print(count)
str=input("Enter the string")
count(str)
