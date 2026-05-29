prompt = "\nHow old is the child and how old are you the parent? "

prompt += "\nEnter 'quit' when you want to end the program. "


while True:

    ages = input(prompt)

    if ages == 'quit':
        break

    else:

        ages = int(ages)

        if ages <= 4  <= 21 :
            combined_price = 10    