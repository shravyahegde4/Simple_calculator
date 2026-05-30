print("============Calculator============")

x = int(input("Enter a number: "))
y = int(input("Enter another number: "))

print("\n1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Result: ", x + y)
elif choice == 2:
    print("Result: ", x - y)
elif choice == 3:
    print("Result: ", x * y)
elif choice == 4:
    print("Result: ", x / y)
else:
    print("Invalid choice")