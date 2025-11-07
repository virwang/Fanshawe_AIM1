'''
File: YunJiungWang_Lab01.py
Author: Yun Jiung Wang
Date: September 11, 2025
Description: This script fulfills the requirements of Lab 1 for the course.
'''

## Requirement #1
## Print "Hello, Python World!" to the console
print("\nRequirement #1")
print("Hello, Python World!")

# Use 3 separate print() calls to print out Welcome To Programming! Set the end parameter on these calls so that the output is all on one line:
print("Welcome", end=" ")
print("To", end=" ")
print("Programming!", end="\n")

## Requirement #2
## Demonstrate the use of basic data types such as integers, floats, and Booleans. Perform addition, subtraction, multiplication, and division operations on these types.

x = 11
y = 2

print("\nRequirement #2")
# Integers and Floats operations
print(" 11 + 2 is [addition] = "+ str(x + y))
print(" 11 - 2 is [subtraction] = "+ str(x - y))
print(" 11 / 2 is [division] = "+ str(x / y))
print(" 11 // 2 is [floor division] = "+ str(x // y) +"\n")

# Number systems (Hex, Octal, Binary)
print("If I have A2 in Hex that equals\n"+ str(int("A2", 16)), "in Decimal.")
print("If I have 74 in Octal that equals\n"+str(int("74", 8)) , "in Decimal.")
print("If I have 11011001 in Binary that equals\n"+ str(int("11011001", 2)), "in Decimal.\n\n")

# Hex multiplication
print("If you were to multiply A1 by 2C in Hex that equals\n"+ str(int("A1", 16) * int("2C", 16)), "in Decimal.\n")
#print(int("A1", 16) * int("2C", 16), " in Decimal.\n")

# Float multiplication
print("12.5 * 7.34 =", round(12.5 * 7.34, 2))

# Sales tax calculation
price = 250
tax_rate = 0.13
total = price * (1 + tax_rate)
print("\nIf you purchased $250 worth of electronics, the total would be $", total, " after 13% sales tax.")


"""Requirement #3
	Include concatenation and splitting operations on strings. Complete the following code:
first_name = "Alice"
last_name = "Yu"
# now print the full name
# now split the name back into a list where there is a space " "

sentence = "Python makes string handling easy"
# now split the sentence into a list and print it
"""
print("\nRequirement #3")
first_name = "Alice"
last_name = "Yu"    
print("Full name:", first_name + " " + last_name)  # Concatenation
full_name = first_name + " " + last_name
name_list = full_name.split(" ")  # Splitting
print("Split name into list: ", name_list)

for name in name_list:
    print("name in name list: "+ name)

sentence = "Python makes string handling easy"
sentence_list = sentence.split(" ")  # Splitting
print("\nSplit sentence into list:", sentence_list)

for word in sentence_list:
    print("word in sentence list: "+ word)

## Requirement #4
'''	Write a Python script that prompts the user to enter their age and prints whether they are eligible to consume alcohol in the Province of Ontario (age ≥ 19). Use if-else statements to handle this. '''
print("\nRequirement #4")

# Prompt user to enter their age
age = int(input("Please enter your age: "))

if age >= 19:
    print("You are eligible to consume alcohol in the Province of Ontario.")
elif age < 0:
    print("Please enter a valid age.")
else:
    print("You are not eligible to consume alcohol in the Province of Ontario.")

## Requirement #5
'''	Create a Python program that accepts a list of student names. Print the names in alphabetical order. '''
print("\nRequirement #5")
# Accept a list of student names
student_names = []

print("Enter student names one by one. Type 'done' to finish.")

while True:
    name = input("Enter a name: ")
    if name.lower() == "done":   # Finish while enter "done"
        break
    if name.strip():             # ignore empty input
        student_names.append(name.strip())

print("number of students:", len(student_names))
print("Student names before sort:", student_names)

# Sort names in alphabetical order
student_names.sort()
# Print sorted names        
print("Student name list in alphabetical order:", student_names)
for name in student_names:
    print("student name in alphabetical order:", name)

print("\nEnd of Lab 1")