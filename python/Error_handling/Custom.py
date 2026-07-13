class NegativeNumberError(Exception):
    """Custom exception for negative numbers"""
    pass

def square_root(number):
    if number < 0 :
        raise NegativeNumberError("Cannot calculate square root of negative numbers")
    return number ** 0.5 
    
try :
    n = int(input("Enter the number "))
    print("Sqare root : ", square_root(n)) 
 
except NegativeNumberError as e:
    print("Custom Error" , e ) 
    
           
    