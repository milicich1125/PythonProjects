def smoking_member(first_name, rank ):
    """We are indentifying the members in the club who currently smoke."""

    member_description = first_name + ' , ' + rank

    return member_description.title()


member = smoking_member('Jan', '33 degree')

print(member)