alien_0 = {'x_position': 0, 'y_position': 25, 'direction':'upwards'}

print(f"Original y-position: {alien_0['y_position']}")


if alien_0['direction'] == 'downwards':
    y_increment = -2

elif alien_0['direction'] == 'upwards':
    y_increment = 2

else:
    y_increment = 0


alien_0['y_position'] = alien_0['y_position'] + y_increment 

print(f"\nNew y-position: {alien_0['y_position']}")