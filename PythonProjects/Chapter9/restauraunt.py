class Restaurant():

    def __init__(self, restaurant_name, cuisine_type):


        self.name = restaurant_name
        self.type = cuisine_type
        self.number_served = 0
        

    def open(self):

        print(f"{restaurant.name.title()} is now open.")

    
    
restaurants = [

    Restaurant('carbon', 'italian'),
    Restaurant('nobu', 'japanese-peruvian'),
    Restaurant('texas de brazil', 'brazilian-charruscian'),
    Restaurant('kiki', 'mediterrenean')
    ]

for restaurant in restaurants:

    print(f"\nMy birthday dinner will be hosted at {restaurant.name.title()}.")
    print(f"They serve {restaurant.type.title()} food there.")
    restaurant.open()


    def set_number_served(self,guests):

        self.number_served = guests


    def increment_number_served(self, increment):

        self.number_served =+ increment


print(f"Numbers served: {(restaurant.number_served)}")

restaurant.number_served = 200
print(f"Number served: {restaurant.number_served}")

restaurant.increment_number_served(100)

print(f"Number served: {restaurant.number_served}")




