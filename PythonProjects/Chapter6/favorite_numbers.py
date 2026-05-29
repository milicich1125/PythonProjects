numbers_poll = {'griselda' : [78,99,100], 
                'henry' : [23,33], 
                'illiad' : [46,97], 
                'lola' : [89,36], 
                'karolina' : [90,95]}

for person, numbers in numbers_poll.items():
    print(f"\n{person.title()}'s favorite numbers are: {numbers}")

    