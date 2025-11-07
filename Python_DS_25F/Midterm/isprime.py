# INFO1249
# Is a number prime?

test_number = int(input("Enter an integer number to test:"))

print("algorithm as given to you in the lab")
for a in range(2,test_number):          # will go up to test_number-1
    if test_number % a == 0:
        print(test_number,"is not prime")
        break           # leave the loop
else:
    # if we get down here, after going the entire loop, then the number is prime
    print(test_number,"is prime")

print("making it a little more efficient, loop only to the square root of the number")
for a in range(2,round(test_number ** 0.5)):
    if test_number % a == 0:
        print(test_number,"is not prime")
        break           # leave the loop
else:
    # if we get down here, after going the entire loop, then the number is prime
    print(test_number,"is prime")
