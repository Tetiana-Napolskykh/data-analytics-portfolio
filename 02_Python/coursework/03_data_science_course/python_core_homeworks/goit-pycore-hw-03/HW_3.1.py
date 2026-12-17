"""
Create a function get_days_from_today(date)
 that calculates the number of days between 
 a given date and the current date.
 """

from datetime import datetime 

def get_days_from_today(date): 

    try:
        target_data=datetime.strptime(date, "%Y-%m-%d").date()
        today=datetime.today().date() 
        delta=today-target_data 
        return delta.days
    
    except ValueError:
        return "Incorrect date format. Expected 'YYYY-MM-DD'"
    
print(get_days_from_today("2025-09-28"))
print(get_days_from_today("1985-05-30"))