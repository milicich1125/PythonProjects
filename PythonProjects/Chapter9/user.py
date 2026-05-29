class User():

    def __init__(self, first_name, last_name, age, location):

        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.location = location
       


    def describe_user(self):

        print(f"\nThe user's first name is {self.first_name} and their last name is {self.last_name}.")
        print(f"Incidentally, their age is {self.age} and they are located in {self.location}.")


    def greet_user(self):
        print(f"\nHello {self.first_name}, how are you doing today?")


user_1 = User('Karoline', 'Leavitt', 34, 'Dallas')
user_1.describe_user()
user_1.greet_user() 

print('---')

user_2 = User('Thomas', 'Paine', 56, 'Pennsylvania')
user_2.describe_user()
user_2.greet_user()

    
