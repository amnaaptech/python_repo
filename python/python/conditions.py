#task 1 
#taking input from user and check the number is positive or negative
#taking input(input method name)
#input metohd by defualt string data
#datatype conversion int()

# num1 = int(input("Enter the number "))
# if num1 > 0:
#     print(f"{num1} is positive number")
# elif num1 < 0 :
#     print(f"{num1} is negative number")
# else:         
#     print(f"{num1} is zero number")


#Task 2 
#taking input  from user and if age is 18 or 18+  user ate eligible otherwise are not eligible


# user = int(input("Enter you're age "))
# if user > 18:
#     print(f"{user} youre eligible")
# elif user < 18 :
#     print(f"{user} youre not eligible")
# else:         
#     print(f"{user} enter valid age")


#Task 3
#taking input from user check the number is prime number or not?


# number = int(input("Enter the numbers :  "))

# if number > 1 : 
#     for i in range (2, number):
#         if(number % i) == 0:
#             print(f"{number} is not a prime number")
#             break
#         else:
#             print(f"{number} is a prime number ") 
#     else:
#           print(f"{number} is not a prime number ") 
                
    
    
number = int(input("Enter the number: "))

if number > 1:
    for i in range(2, number):
        if number % i == 0:
            print(f"{number} is not a prime number")
            break
    else:
        print(f"{number} is a prime number")
else:
    print(f"{number} is not a prime number")    