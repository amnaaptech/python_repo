

#data hiding (private variables)
#public methods (setter , getter)
#getter(print, access data)
#setter (edit value, add value)

class BankAccount:
    def __init__(self, balance):
    #create private variable _balance
        self.__balance = balance
     #create public variable _amounot
    def deposite(self, amount):
        self.__balance +=amount
        print(f"balance updated {self.__balance}")
        
accounts1 = BankAccount(10)
accounts1.deposite(500)     
        
#car e.ig
class Car:
    def __init__(self,make,model,year):
        self._make = make        
        self._model = model        
        self._year = year        
        self._speed= speed = 0 # intial spead is 0 
        
    #getter methods
    def get_spead(self):
        return self._speed
    
    def set_spead(self,_speed):
      if _speed < 0:
          print("Spead cannot be negative")
          
    #method to simulate accelerating the car
    def display_info(self):
        return f"{self._year} {self._make} {self._model}"
    
    #method
    def accelerate(self):
        self._speed +=5
        print("Accelerating! speed is now:{self._speed} km/h")
    
    def brak(self):
        if self._speed > 0:
            self._speed -= 5 
            print("braking! speed is now:{self._speed} km/h")
        else:
            print("The Car is already stopped")
     
my_car = Car("Toyota" , "Carolla" , 2022) 

print(my_car.display_info()) #display car info

print(f"Cureent speed: {my_car.get_spead()} km/h")

my_car.set_spead(-20)

my_car.accelerate()
my_car.brak()
          
                         
                   