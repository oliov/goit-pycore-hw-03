from datetime import datetime, timedelta



def get_upcoming_birthdays(users) -> list:
    try: 
        upcoming_congratulations = [] # keeps congratulations date
        for user in users: 

            today = datetime.today().date() # keeps today date

            # takes date from input, replaces year and saves it 
            upcoming = datetime.strptime(user['birthday'], '%Y.%m.%d').replace(year=today.year).date() 

            saturday = upcoming.weekday() == 5 # does upcoming date is saturday?
            sunday = upcoming.weekday() == 6 #  sunday?
            
            # checks if date is in 7 days range
            if today <= upcoming <= today + timedelta(days=6): 
                if saturday:
                    upcoming += timedelta(days=2) # shift congrats date by 2 days 
                if sunday:
                    upcoming += timedelta(days=1) #shifts on 1 day 

                #saves date in resulting list
                upcoming_congratulations.append({'name': user['name'], 'congratulation_date': upcoming.strftime('%Y.%m.%d')}) 

        return upcoming_congratulations 

    except Exception as err_msg: # catches errors
        print(err_msg) 

users = [
    {"name": "John Doe", "birthday": "1985.10.18"},
    {"name": "Jane Smith", "birthday": "1990.10.12"}
]


upcoming_congratulations = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_congratulations) 