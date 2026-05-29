class Dog():

    """A simple attempt to model a dog."""

    def __init__ (self, name, age):

        self.name = name
        self.age = age

        
        

    def sit(self):

            print(self.name.title() + " is now sitting. ")

    def roll_over(self):

            print(self.name.title() + " rolled over! ")   

    
    
my_dog = Dog('willie', 6)
your_dog = Dog('lucy', 3)




print(f"My dog's name is {my_dog.name.title()}.")
print(f"My dog's age is {str(my_dog.age)} years old.")
my_dog.sit()

print(f"Your dog's name is {your_dog.name.title()}.")
print(f"Your dog's age is {your_dog.age}.")
your_dog.sit()

