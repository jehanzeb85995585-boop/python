num = eval(input("enter a number"))
a = 0
b = 1
count = 0
while count < num:
  print(a)
  c = a+b
  a = b
  b = c
  count += 1