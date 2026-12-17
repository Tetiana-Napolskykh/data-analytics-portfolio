"""
Write a function get_numbers_ticket(min, max, quantity)
 that helps generate a set of unique random numbers 
 for a lottery within the given parameters.
"""

import random

def get_numbers_ticket(min_val, max_val, quantity):
    
    if not (1<=min_val<=max_val<=1000 and 1<=quantity<=(max_val-min_val+1)):
        return[]
    
    numbers=random.sample(range(min_val, max_val+1), quantity)
    numbers.sort()
    return numbers

lottery_numbers = get_numbers_ticket(1, 49, 6)
print('Your lottery numbers:', lottery_numbers)

print(get_numbers_ticket(10, 5, 3))
print(get_numbers_ticket(1, 36, 5))