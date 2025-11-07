# INFO-6143 Python
# Fanshawe College
# Darryl Bedford
# Week 5 Examples
# October 3, 2025

# lists
x = list(('apple', 'banana', 'cherry'))
print(x[-1])

y = ('apple', 'banana', 'cherry')
print(y[-1])

print("2D arrays")
rows, cols = (5, 5)
# method 2 1st approach
arr = [[0]*cols]*rows
# let's change the first element of the 
# first row to 1 and print the array
arr[0][0] = 1
for row in arr:
    print(row)

print("properly generating a 2D array")
# method 2 2nd approach
arr = [[0 for i in range(cols)] for j in range(rows)]
 
arr[0][0] = 1
for row in arr:
    print(row)

# Tuples
y = ('apple', 'apple', 'banana', 'cherry')
print(y)

print("slice")
x=(1,2,3,4,7)
y = x[::-1]
print(y)

print("experiment")
x = (1,2,[3,4])
# can't do this
#x[1].append(5)
#but we could do this
x[2].append(5)
print(x)


# Sets
z = {'apple','apple','banana','cherry'}
print(z)
print('z len',len(z))
#I cannot do this
#print(z[-1])

# this will not work because set() takes only one parameter
#a  = set(1,2,3)

def my_function(aSet):
    print("inside ",aSet)
    aSet.add(5)
    print("leaving ",aSet)

mySet = { 3,4,6}
print("value before calling function ",mySet)
my_function(mySet)
# 2nd call would make no difference, the 5 can't be added twice
# my_function(mySet)
print("value after calling function ",mySet)
