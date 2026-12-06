num1 = float(input("enter first number:"))
num2 = float(input("enter second number:2"))

total = num1 + num2

if total % 2 == 0:
 print(f"The sum is {total}")
 print(f"{total} is an even number")
else:
  print(f"The sum is {total}")
  print(f"{total} is an odd number")