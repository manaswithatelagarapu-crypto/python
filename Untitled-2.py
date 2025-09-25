num =[10,-5,3,7,-8]
for i in num:
    if i< 0 :  
        print("skipping the number")
        continue #skip negative 
    print(i)

   
   #  skip multiples of 3
num=[5,15,9,20,12]
for i in num:
    if i%3== 0:
        print(f"skipping {i} the multiple of 3")
        continue 


print (i)

# if statement 
for i in range (1,10):

    if  i%5== 0:
        pass
    print ( "Number:",i)

#Type conversions:
my_list =[1,2,3,4]
my_tuple =tuple(my_list)
print(my_tuple)

my_tuple =(5,6,7)
my_list =(my_tuple)
print(my_list)
print(type(my_list))

my__list =[1,2,2,3,3,4]
my_set =set(my_list)
print(my_set)
print(type(my_set))

my_set ={10,20,30}
my_list =list(my_set)
print(my_list )

students ={'name':'john','age':20,'grade':'A'}
key_list =list(students.keys())
print (key_list)

student ={'name':'john','age':20,'grade':'A'}
values_list =list(student.values())
print (values_list)

student ={'name': 'john','age':20}
items_list =list(student.items())
print(items_list)