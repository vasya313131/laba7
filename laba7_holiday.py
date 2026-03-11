import requests
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()
second_key = os.getenv("API_KEY_2")

country = input("Введите обозначение страны (например: RU, US, EN): ")
year = 2025
month = int(input("Введите месяц праздника (1-12): "))
url = f"https://holidayapi.com/v1/holidays?key={second_key}&country={country}&year={year}&pretty"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
else:
    print(f"Ошибка запроса: {response.status_code}")

holidays = data.get('holidays')

if not holidays:
    print("Праздники не найдены.")
    exit()

result = []
for holiday in holidays:
    date_of_holiday = datetime.strptime(holiday['date'], '%Y-%m-%d')

    if date_of_holiday.month == month:
        info = {
            "name":holiday['name'],
            "date":holiday['date'],
            "public":holiday['public']
        }
        result.append(info)

if result:
    print(f"\nПраздники в месяце {month} для страны {country}:")
    for holiday in result:
        publicity = "публичный" if holiday['public'] else "неофициальный"
        print(f"  {holiday['date']} — {holiday['name']} ({publicity})")
else:
    print(f"В месяце {month} праздников не найдено.")
