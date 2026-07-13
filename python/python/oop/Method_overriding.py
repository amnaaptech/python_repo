#method overriding
class Animal:
    def sound(self):
        return "some generic sound"

#method overriding
class Cat(Animal):
    def sound(self):
        return "Meow"
    

#method overriding
class Dog(Animal):
    def sound(self):
        return "Bark Bark"
    
d1 = Dog()
print(d1.sound()) 


c1 = Cat()
print(c1.sound()) 

a1 = Animal()
print(a1.sound()) 