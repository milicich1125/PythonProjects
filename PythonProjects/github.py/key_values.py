def friend(first_name, last_name, middle_name = None):
    """Let me tell you about my best friend."""



    if middle_name:

        full_name = first_name + ' ' + middle_name + ' ' + last_name
        print(full_name.title())

    else:
       full_name = first_name + ' ' + last_name
       print(full_name.title())

    
print(friend(last_name = 'michael', first_name = 'brandon' ))
print(friend(middle_name = 'josey', last_name = 'davis', first_name = 'antony'))
print(friend(last_name = 'humphrey', first_name = 'madison', middle_name = 'laura'))