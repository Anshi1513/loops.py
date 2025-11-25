name="Anshika"
for i in name:
    print(i)

for j in range(10):
    print(i)    

for x in range(11,34):
    print(x)
for y in range(1,10,2):
    print(y)    

#Python program to print the multiplicatio 23x(1 to 10)
for i in range(1,11):
    print(f"23x{i} = {23*i}")

i= 1
while i<6:
    print(i)
    i+=1   

n=int(input("Enter the number of rows"))
for i in range(1,n+1):
    for j in range(i):
        print('*',end=" ")
    print()  


sum=0
for i in range(1,56):
    sum=sum+i
print("Sum : ",sum)    


sum=0
for i in range(1,56):
    sum=sum+i*i
print("Sum : ",sum) 

sum=0
for i in range(1,51,2):
    sum=sum+i
print("Sum : ",sum)   


num=int(input("Enter a number to be checked :"))

flag=False

if num > 1:

    for i in range(2,num):
     if (num % i) ==0:
        flag=True
        break
       
if flag:
    print(num,"it is not a prime number")
else:
    print(num,"it is a prime number")    