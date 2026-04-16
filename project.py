# ============================================
# SIMPLE PYTHON ALL-IN-ONE PROGRAM (SINGLE PAGE)
# ============================================

# 1. Print Hello World
print("Hello, World!")

# 2. Add Two Numbers
a = 5
b = 3
print("Sum:", a + b)

# 3. User Input
name = input("Enter your name: ")
print("Hello", name)

# 4. If Condition
num = int(input("Enter a number: "))

if num > 5:
    print("Number is greater than 5")
else:
    print("Number is 5 or less")

# 5. Loop Example
print("Loop Output:")
for i in range(5):
    print(i)

# 6. Simple Function
def greet(user):
    return "Welcome " + user

print(greet(name))

# 7. List Example
numbers = [1, 2, 3, 4, 5]
print("List:", numbers)

# 8. Loop through List
print("List Items:")
for n in numbers:
    print(n)

# 9. Dictionary Example
student = {
    "name": name,
    "age": 20,
    "course": "AI & ML"
}

print("Student Details:", student)

# 10. While Loop
count = 0
while count < 3:
    print("Count:", count)
    count += 1

# ============================================
# END OF PROGRAM
# ============================================