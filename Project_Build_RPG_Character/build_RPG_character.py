full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    # Validation du nom
    if type(name) is not str:
        return 'The character name should be a string.'
    if name == '':
        return 'The character should have a name.'
    if len(name) > 10:
        return 'The character name is too long.'
    if ' ' in name:
        return 'The character name should not contain spaces.'

    # Validation des stats
    for stat in (strength, intelligence, charisma):
        if type(stat) is not int:
            return 'All stats should be integers.'
        if stat < 1:
            return 'All stats should be no less than 1.'
        if stat > 4:
            return 'All stats should be no more than 4.'
    if strength + intelligence + charisma != 7:
        return 'The character should start with 7 points.'

    return (
        f"{name}\n"
        f"STR {full_dot * strength}{empty_dot * (10 - strength)}\n"
        f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}\n"
        f"CHA {full_dot * charisma}{empty_dot * (10 - charisma)}"
    )
