'''
Largest & Smallest Number
Ask the user to enter 7 numbers.

Find and print:
- The largest number
- The smallest number
'''
number=int(input("Enter the number: "))
largest=number
smallest=number
for i in range(1,8):
  number=int(input("Enter the number: "))  
  if number>largest:
        largest=number
  if number<smallest:
        smallest=number
print(f"The largest number is:{largest}")
print(f"The smallest number is:{smallest}")

        
        