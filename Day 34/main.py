#age: int
#name: str
#height: float
#is_human: bool

def police_checking(age: int) ->bool: # this is type hint

    if age>18:
        can_drive = True
    else:
        can_drive= False

    return can_drive