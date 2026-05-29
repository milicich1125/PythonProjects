sandwich_orders = ['pastrami','bologna', 'turkey ham', 'hickory smoked', 'pastrami','pastrami']

finished_sandwiches = []

print("Unfortunately, the deli has run out Pastrami.")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')


while sandwich_orders:

    current_order = sandwich_orders.pop()

    print(f"\nWe are currently making your {current_order.title()} sandwich. ")

    finished_sandwiches.append(current_order)

print("\nThe following sandwiches were made: ")

for finished_sandwich in finished_sandwiches:
    print(f"{finished_sandwich.title()} sandwich")
