'''
File: YunJiung_Lab02.py
Author: Yun Jiung Wang
Date: September 18, 2025
Description: This script fulfills the requirements of Lab 2 for the course.
'''

import math

# Requirement #1
print("#Requirement #1 start:")
# Enter a word to test, blank to exit
while True:
    word = input("Enter a word to test, blank to exit: ").strip()
    if word == "":
        print("Exiting program...")
        break
    # convert the word to lowercase for case-insensitive comparison
    lower_word = word.lower()
    word.upper()
    # check if the word is a palindrome
    if lower_word == lower_word[::-1]:
        print(word, "is a palindrome")
    else:
        print(word, "is not a palindrome")

print("# Requirement #1 complete\n")
# Requirement #2
print("#Requirement #2 start:\n")
# list of lists to test
r2_list = [ 
[1, 2, 3, 5, 7, 7, 0] ,
['Red', 'Green', 'Blue'],
[1, 0, 0, 1, 0, 0],
[1, 0, 0, 1, 0, 0, 1],
['Red', 'Yellow', 'Green', 'Yellow', 'Red'] 
]

# if the list is a  palindrome
for i in r2_list:
    print(i, i == i[::-1])
    
print("\n# Requirement #2 complete\n")

# Requirement #3
print("# Requirement #3 start:\n")
# list of integer values
r3_list = [1024, 512, 256, 128, 64, 32, 4] 
# result of multipled all the integer values together
#  multiples all the integer values together 
n = math.prod(r3_list)

print("Requiremen #3\n"+str(n),end="\n")    
print("\n # Requirement #3 complete\n")