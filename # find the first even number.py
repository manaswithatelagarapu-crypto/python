 # find the first even number
num =int(input ("Enter the first number"))
for i in range(1,num):
    if  i%2== 0:
        print (f"Found first even number")
        break
    print ( "Number:",i)
    