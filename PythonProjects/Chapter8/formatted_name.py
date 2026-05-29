def greet_guests(middle_name, first_name, last_name):


    
    if middle_name in greet_guests:

        space = ' '

        message = first_name + space + middle_name + ' ' + last_name
        return message
    
    else:

        space = ' '
        message = first_name + space + last_name
        return message

print(greet_guests(first_name ='Jonny', middle_name ='Bose', last_name ='Caldwell'))
print(greet_guests(first_name = 'Brandon', last_name = 'Michael'))