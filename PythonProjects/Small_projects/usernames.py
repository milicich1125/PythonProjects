current_users = ['killad3000', 'joeel45', 'katieduhz', 'gogurt6']

new_users = ['Killad3000', 'Joeel45', 'herchavec', 'whosboss']

for new_user in new_users:
    if new_user.lower() in current_users:
        print(f"Sorry we are afraid the username {new_user} is unavailable.")

    else:
        print(f"{new_user} is available.")    