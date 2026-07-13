
#range n-1 thk chlti hai
# for i in range(1,101):
#     print(f"iteration of {i}")
    
 # while loop
 #intilization 
# count = 1
#  #condition
# while count <=5:
#      print(count)
#  #print statement    
#  #increment / decrement
#      count +=1
     
  
  #print 1 to 10,  
  #counting me small value dengai
  #then count kron ager 1 , 10 se small hai tu 1 ase 10 thk print krdo with 1 increment   
# counting = 1
# while counting <= 10:
#     print(counting)
#     counting +=1  
    

#break statement
#loop compeletltey stop
# for a in range(1,20):
#     if a == 7:
#         break
#     print(a)
    
#continue statement

# for b in range(1,20):
#    if b == 7 :   #7 pr jse jai ga skip krdy ga or next number pr jai ga 
#        continue
#    print(f"{b} using continue")
  

#pass statement
 
# for c in range(3):
#          if c == 1:
#              pass
# print(c)     

#list of square
# squares = [x ** 2 for x in range(1,6)]
# print(squares)

#list of cubes

# cubes = [y**3 for y in range(1,8)]
# print(cubes)


# #list of even number
# even_number = [x for x in range(1,11) if x % 2 == 0]
# print(even_number)

# #list of odd number

# odd_number = [v for v in range(1,11) if v % 2 != 0 ]
# print(odd_number)

prime_numbers = [n for n in range(1, 10) 
                 if n > 1 and all(n % i != 0 for i in range(2, n))]

print(prime_numbers)

#convert upper case

course_names = ["python","php","dotnet","tableau","mysql","dart","mern"]
upper_case = [name.upper() for name in course_names]
print(upper_case)

