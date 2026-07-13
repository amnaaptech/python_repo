#unexpected errors who we dont know , unknown errors

try:
    x = int(input("Enter the  first number "))
    y = int(input("Enter the second number "))
    print("Division Result : " , x / y )
 
except ValueError:
    print("Enter the integer only ")
    
except Exception as e:
    print("Unexpected error : " , e )

    
    
        