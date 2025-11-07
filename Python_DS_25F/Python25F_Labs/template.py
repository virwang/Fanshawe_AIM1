import random

def isPrime(random_num,min,max):

    if random_num<=1:
        return False
    
    for i in range(min,max):
        if i%random_num ==0:
            return False
    
    return True  

def main():
    try:
   
        min= int(input('Enter Min:'))
        max = int(input('Enter Max:'))

        random_int = random.randint(min,max)

        if isPrime(random_int,min,max) == True:
            print(f'random_int #{random_int} is Prime')
        else:
            print(f'random_int #{random_int} is not Prime')    
    except ValueError:
        print('User Enter invalid number')


if __name__ == "__main__":
    main()       