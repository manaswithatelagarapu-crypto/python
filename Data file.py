f= open("data.txt","w")
f. write("hello,python!\n")
f.(close)
write lines()
f=open("data.txt","w")
f.writelines(["line1\n,line2\n,line3\n"])
f.close()

f=open("data.txt,""r")
print (f.read())
print(f.read5)
f.close()
# read line()
f=open("data.txt","r")
print(f.readline()) # first line
print (f.readline()) #second line
f.close()

f=open("data.txt","r")
print(f.read(5))
print("pointerat:",) #show position

