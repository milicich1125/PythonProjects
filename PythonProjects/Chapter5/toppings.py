available_toppings = ['olives', 'kale', 'radishes', 'sausage', 'onions']

requested_toppings = ['olives', 'kale', 'pepperoni', 'pineapple']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"We will happily add {requested_topping}.")

    else:
        print(f"Sorry, unfortunately we are out of {requested_topping}.") 

print("\nWe are almost done making your pizza.")           
              
