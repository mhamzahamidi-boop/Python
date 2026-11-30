#Python Important Concepts – Short Notes
#1. Python Basics
#Concept	Short Definition
#Variable	Data store karne ke liye naam.
#Data Types	Data ki type batate hain.
#Input	User se data lena.
#Output	Screen par result dikhana.
#Type Casting	Ek data type ko doosre mein convert karna.
#Operators	Calculations aur comparisons karna.#

#code example:

name = "Hamza"       # Variable
age = 22             # Integer
price = 10.5         # Float
is_student = True    # Boolean

name = input("Name: ")
print(name)

age = int("22")      # Type casting
print(10 + 5)        # Operator

#===================================================

#2. Conditional Statements
#Concept	Short Definition
#if	Condition true ho to code chalega.
#elif	Dusri condition check karta hai.
#else	Jab koi condition true na ho.
#Nested if	if ke andar if lagana.
#Ternary	Ek line mein if-else likhna.
#Membership	Check karna ke item mojood hai ya nahi.

# code example:

age = 20

if age >= 18:
    print("Adult")
elif age == 17:
    print("Almost adult")
else:
    print("Child")

# Ternary
result = "Pass" if age >= 18 else "Fail"

# Membership
print("a" in "hamza")

#===========================================


#3. Loops
#Concept	Short Definition
#for	Sequence par repeat karna.
#while	Condition true hone tak repeat karna.
#break	Loop ko stop karna.
#continue	Current iteration skip karna.
#pass	Filhal kuch na karna.
#range	Numbers ki sequence banana.
#enumerate	Index aur value dono dena.
#zip	Multiple sequences ko combine karna.

#code example:

for i in range(5):
    print(i)

count = 1
while count <= 3:
    print(count)
    count += 1

# break
for i in range(5):
    if i == 3:
        break

# continue
for i in range(5):
    if i == 2:
        continue
    print(i)

# enumerate
names = ["Ali", "Hamza"]
for index, name in enumerate(names):
    print(index, name)

# zip
names = ["Ali", "Hamza"]
ages = [20, 22]
for name, age in zip(names, ages):
    print(name, age)


#==============================================

#4. Data Structures
#Concept	Short Definition
#String	Text store karna.
#List	Multiple values store karna, change bhi kar sakte hain.
#Tuple	Multiple values store karna, change nahi kar sakte.
#Dictionary	Key aur value mein data store karna.
#Set	Unique values store karna.
#List Comprehension	Short way mein list banana.

#code example:

# String
name = "Hamza"
print(name.upper())

# List
fruits = ["Apple", "Mango"]
fruits.append("Banana")

# Tuple
numbers = (10, 20, 30)

# Dictionary
student = {"name": "Hamza", "age": 22}
print(student.get("name"))

# Set
nums = {1, 2, 2, 3}
print(nums)

# List comprehension
squares = [x*x for x in range(5)]
print(squares)