# multiplication_table.py

# Ask the user to input a number
number = int(input("Enter a number: "))

print(f"\nMultiplication Table for {number}")
print("-" * 30)

# Print the multiplication table from 1 to 10
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# Bonus: Nested loop to print tables for numbers 1–5
print("\nBonus: Multiplication Tables from 1 to 5")
print("-" * 40)

for num in range(1, 6):
    print(f"\nTable for {num}")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
