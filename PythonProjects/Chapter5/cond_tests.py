characters_killed = ['augustus2300', 'valient11', 'okochasoul', 'xviromans']

characters_killed.remove('xviromans')

characters_killed.append('xviromans')

if 'xviromans' in characters_killed:
    print("Yes he is present.")


if 'xviromans' not in characters_killed:
    print("No, he is not in here.")