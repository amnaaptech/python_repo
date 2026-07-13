#funtion is reuseable block of code that perfrom a speeicfic task
#function help 

#posistional argumetns
#keyword argumetns
#defult arguemtns
#without parameter


#without parameter
def display():
    print("Python funtion")    
display()   


#with parameter
def add(a, b):
    print(a + b)
add(80,3)
    
    
#keyword arguments funtion
def person(name, age):
    print(f"Student name is :  {name} and his/her age is: {age}")
person(name = "Amna",age = 18)    


def person1(name, age):
     print("Name: " , name)    
     print("Age: " , age)    
person1(name = "Ahmed",age = 19)


#defualt arguments
def message(user="Guest"):
    print("Welcome,",user) 
message()
message("Mishal")    

#return values from functions
def multiply(a,b):
    return a * b 
result = multiply(5,9)
print(result)    