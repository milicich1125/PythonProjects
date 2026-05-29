prompt = "\nWhat 2 toppings do you want on your pizza? "

prompt += "\nEnter 'quit' when you are done adding toppings. "


while True:

    toppings = input(prompt)

    if toppings == 'quit':
        break

    else:
        print(f"We would be glad to add {toppings.title()}!")