prompt = "\nPlease enter the toppings you would like on your pizza: "

prompt += "\nEnter 'quit' when you have finished customizing your pizza. " 

toppings = ""

active = True

while active:

    toppings = input(prompt)

    if toppings == 'quit':
      active = False    

    else:
       print(f"We would love to add {toppings.title()} to your pizza.")