Python Interview – Important Questions & Answers
1. What is Python?
Python is a high-level, interpreted programming language used to develop software, websites, applications and automation.
2. What is a Variable?
A variable is used to store data in a program.
3. What are Data Types?
Data types define the type of data, such as integer, string, float and boolean.
4. What is a Loop?
A loop is used to execute a block of code repeatedly.

Types: for loop and while loop.
5. What is a Function?
A function is a reusable block of code that performs a specific task.
6. What is the Difference Between for and while Loop?
- for: Used to iterate over a sequence.
- while: Runs as long as a condition is true.
7. What is an if-else Statement?
It is used to make decisions based on conditions.
8. What is a List?
A list is used to store multiple items in a single variable. It is changeable.
9. What is a Tuple?
A tuple stores multiple items and cannot be changed after creation.
10. What is a Dictionary?
A dictionary stores data in key-value pairs.
11. What is a Set?
A set is a collection of unique elements.
12. What is a String?
A string is a sequence of characters used to store text.
13. What is OOP?
OOP stands for Object-Oriented Programming. It is based on classes and objects.
14. What is a Class?
A class is a blueprint for creating objects.
15. What is an Object?
An object is an instance of a class.
16. What is Exception Handling?
It is used to handle errors using try and except.
17. What is File Handling?
It is used to read, write and manage files.
18. What is a Module?
A module is a Python file containing reusable code.
19. What is an API?
An API allows different applications to communicate and exchange data.
20. What is the Difference Between print and return?
- print() displays output on the screen.
- return sends a result back from a function.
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
