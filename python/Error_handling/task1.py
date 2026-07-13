#expected error , who we know
try:
    num = int(input( " Enter the number "))
    result = 10/num
    print("Result : ", result)


#ValueError  >>system define, and ye datatype check krta hai
except ValueError:
    print("Error : You must enter a valid integer")
 
#ZeroDivisionError  >>system define, and ye value ko zero se divide nh krne deta 
except ZeroDivisionError:  
    print("Error : Division by Zero is not allow")
    
        