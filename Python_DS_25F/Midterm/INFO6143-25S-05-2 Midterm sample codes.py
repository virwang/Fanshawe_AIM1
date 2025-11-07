def myfunc():
    
    x = 300
    def myinnerfunc():
        nonlocal x
        x = 5
        print(x)
    myinnerfunc()
    print(x)
    
myfunc() 

y = [1, 2, 3, 4, 5, 6, 73, 75, 101, 110]
print(1 in y)
print(5 in y)

for x in range(2, 30, 3):
   print(x)

for x in range(0,len(y),2):
    print(y[x])


