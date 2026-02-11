#1
while True:
 try:
  first_num = int(input("enter first number:"))
  second_num = int(input("enter second number:"))
  print(first_num / second_num)
  break
 except ZeroDivisionError:
  print("division by zero")
 except ValueError:
  print("invalid input")

#2

def number(a,b):
 try:
  result = a / b
  print(result)


 except ZeroDivisionError:
   print("division by zero")


print(number(10,5))
print(number(18,7))
print(number(110,0))

#3
try:
 x = [1 , 6 ,7]
 print(x[8])
 except IndexError:
 print("index out of range")

#4
try;
 with open("myresult.txt ") as file1:
  print(file1.read())
 except IOError:
  print("file not found")

#5
 #???

#6
