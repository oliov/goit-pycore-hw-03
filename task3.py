import re


sample = "067\\t123 4567"

def normalize_phone(phone_number) -> str:
    regex_pattern = r"\d" #finds all digits in string
    tlf_raw = (re.findall(regex_pattern, phone_number)) 

    # dirty hack ahead. we know that number always will be 9 digits total. 
    # finds all digits, slice last 9, then add +380 prefix
    tlf_clear = '+380' + (''.join(tlf_raw[-9:])) 
    return tlf_clear
     
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

#print(normalize_phone(sample))