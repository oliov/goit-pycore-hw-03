from datetime import datetime, timedelta


'''
takes DATE in YYYY-mm-dd format and returns delta between now and DATE
'''
def get_days_for_today_date(date='1991-08-24') -> int:
    try:
        date_start = datetime.strptime(date, "%Y-%m-%d") #initializes datetime object with input string
        date_now = datetime.today() #saves current date

        delta = date_now.toordinal() - date_start.toordinal() #calculates delta
        
        return delta
    
    except Exception as err_msg: #catches errors if something bad happens
        print(err_msg)



print(get_days_for_today_date())