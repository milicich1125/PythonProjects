prompt = "Hello, how many guests? "

guests = input(prompt)
guests = int(guests)

if guests > 8:

    print("\nI am sorry but you will have to wait 15-20 minutes.")

else:

    print("\nYour table is right this way, follow me.")