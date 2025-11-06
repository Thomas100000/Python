lst1=[1,2,3,4,5]
lst2=[6,7,8,3]
if len(lst1)==len(lst2):
    print("Both have same length")
else:
    print("Both have different length")
s1=0
s2=0
for i in range(len(lst1)):
    s1=s1+lst1[i]
print(s1)
for i in range(len(lst2)):
    s2=s2+lst2[i]
print(s2)
if s1==s2:
    print("Same")
else:
    print("Different")
print("The common element in the list is:")
for i in lst1:
    for j in lst2:
        if i==j:
            print(i)