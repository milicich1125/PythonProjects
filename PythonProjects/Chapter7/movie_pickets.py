prompt = "\nWhat is your age? "
prompt += "\nEnter 'quit' when you want the program to end. "


while True:

    age = input(prompt)
    

    if age == 'quit':
        break

    else:
        age = int(age)

        if age <= 3:

            price = 0

        elif age <= 12:
            price = 10

        else:
            price = 15
        print(f"\nYour cost of entry is ${price} dollars. ")     

        







    
       


