my_foods = ['pizza', 'burgers', 'tacos', 'fries', 'hotdogs']

friend_foods = my_foods [:]

my_foods.append('canoli')
friend_foods.append('ice cream')



print("My favorite foods are:\n")

for food in my_foods:
    print(food.title())

print("\nMy friend's favorite foods are:\n")

for food in friend_foods:
    print(food.title())