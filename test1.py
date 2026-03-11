# Sample Python Program

print("Welcome to Python Sample Program")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

print("Counting numbers from 1 to 5:")

for i in range(1, 6):
    print(i)

print("Program finished successfully!")
