import random 

def get_numbers_ticket(min=1, max=1000, quantity=100) -> list:

    try: 
        # checks input 
        if min < 0 or max > 1000: return [] # range must be between 1 and 1000
        if quantity > max or quantity < min: return [] # quantity must be between min and max


        number = range(min, max+1) # generates number sequence
        bingo = random.sample(number, quantity) # randomly selects numbers
        return sorted(bingo) 

    except: return [] # last resort catch

print(get_numbers_ticket(1, 1000, 6))
