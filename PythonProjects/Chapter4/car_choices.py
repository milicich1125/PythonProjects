brands = ['tesla','ford', 'lucid', 'volvo','chevy', 'bmw', 'mercedes']

print("These are my top three choices in my quest to purchase a new vehicle:")

for car in brands [:3]:
    print(car.title())

print("These are my bottom three choices in my quest to purchase a new vehicle.")

for car in brands [-3:]:
    print(car.title())