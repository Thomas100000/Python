
def string(str):
  if str.endswith("ing"):
    str=str+"ly"
  else:
    str=str+"ing"
  print(str)
str=input("Enter the string")
string(str)