prompt = input("\nHello dear guest, may we ask how old you are? ")

prompt += ("\nEnter 'quit' when you are finished with the session. ")

age = input(prompt)
age = str(age)

active = True


while True: 

    if age == 'quit':
        active = False

        break

    else:
        age = input(prompt)
        print(f"Oh wow, you are {age} years old. ")
