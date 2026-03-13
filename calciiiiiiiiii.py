from abc import ABC, abstractmethod
class CALBase(ABC):
    @abstractmethod
    def addition(self):
        pass
    @abstractmethod
    def subtraction(self):
        pass
    @abstractmethod
    def multiplication(self):
        pass
    @abstractmethod
    def Division(self):
        pass
    @abstractmethod
    def modulus(self):
        pass
    @abstractmethod
    def power(self):
        pass
class CAL(CALBase):
    def addition(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the elment"))
        print("The sum of two numbers is:",x+y)
    def subtraction(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the element"))
        print("The subtraction of two numbers is:",x-y)
    def multiplication(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the element"))
        print("The multiplication of two numbers is:",x*y)
    def Division(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the element"))
        print("The division of two numbers is:",x/y)
    def modulus(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the element"))
        print("The modulus of two numbers is:",x%y)
    def power(self):
        x = int(input("Enter the element"))
        y = int(input("Enter the element"))
        print("The power of two numbers is:",x**y)
cal=CAL()
while True:
    print("\n CAL ")
    print("addition")
    print("subtraction")
    print("multiplication")
    print("division")
    print("modulus")
    print("power")
    choice=int(input("Enter your choice"))
    if choice == 1:
        cal.addition()
    elif choice == 2:
        cal.subtraction()
    elif choice == 3:
        cal.multiplication()
    elif choice == 4:
        cal.subtraction()
    elif choice == 5:
        cal.subtraction()
    elif choice == 6:
        cal.subtraction()
        break
    else:
        print("Invalid option")
    
        
    
        
        
    
    
