def weight_of_object(mass, gravity = 9.81):

    weight = str(mass*gravity) + ' N '

    return weight


print('Weight of object in Newtons: ' , weight_of_object(100))
print('Weight of object in Newtons: ' , weight_of_object(100, 1.62))
