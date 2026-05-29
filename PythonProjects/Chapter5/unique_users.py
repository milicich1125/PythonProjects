current_users = ['johndoe3000', 'hellenkeller', 'kdokc', 'uriellol', 'milicich']

new_users = ['ketamineaddict', 'drugabuser45', 'Johndoe3000', 'hellenkeller', 'valerieeramos']

for user in new_users:
    if user.lower() in current_users:
        print("Sorry, that username is taken.")

    else:
        print(f"\n{user} is available.")

