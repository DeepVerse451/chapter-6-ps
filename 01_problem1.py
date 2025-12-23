'''a1 = int(input("enter number 1: "))
a2 = int(input("enter number 2: "))
a3 = int(input("enter number 3: "))
a4 = int(input("enter number 4: "))

if(a1>a2 and a1>a3 and a1>a4):
    print("greatest number is a1:", a1)

elif(a2>a1 and a2>a3 and a2>a4):
    print("greatest number is a2:", a2)

elif(a3>a1 and a3>a2 and a3>a4):
    print("greatest number is a3:", a3)

elif(a4>a1 and a4>a2 and a4>a3):
    print("greatest number is a4:", a4)'''
#next is the other way to do it, this is so i don't have to write line multiple times. i would be using for i in range and also i would be making f string
'''numbers= []

for i in range(4):

    n = int(input(f"enter number {i+1}: "))

    numbers.append(n)

greatest = max(numbers)

print("greatest number is:", greatest)'''

#the next way would be used to rectify the error made my user

numbers = []

while len(numbers) < 4:
    try:
        n=int(input(f"enter number {len(numbers)+1}: "))
        numbers.append(n)
    except ValueError:
        print("please enter a valid integer")

print("greatest number is: ", max(numbers))

