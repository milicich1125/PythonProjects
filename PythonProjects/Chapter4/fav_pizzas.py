my_pizzas = ['pepperoni', 'sausage', 'pineapple']
friend_pizzas = my_pizzas [:]

my_pizzas.append('peppers')

friend_pizzas.append('spinach')

print("My favorite pizzas are:\n")

for pizza in my_pizzas:
    print(pizza.title())

print("\nMy friend's favorite pizzas are:\n")

for pizza in friend_pizzas:
    print(pizza.title())

