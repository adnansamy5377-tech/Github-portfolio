number=int(input("Enter the number: "))
factorial=1
for i in range(1,number):
   factorial=factorial*number
   number-=1

print(f"factorial:{factorial}").c