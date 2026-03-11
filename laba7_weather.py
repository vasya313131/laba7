import requests
from dotenv import load_dotenv
import os

load_dotenv()
first_key = os.getenv("API_KEY_1")
city_name = input("Write the name of the city in english to see the weather: ")

url =  f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&lang=ru&appid={first_key}&units=metric'
response = requests.get(url)
if response.status_code == 200:
        data = response.json()
else:
    print("error")

temperature = data['main']['temp']
humidity = data['main']['humidity']
pressure = data['main']['pressure']
description = data['weather'][0]['description']
wind = data['wind']['speed']
city_name_rus = data['name']

result = f"Погода в городе {city_name_rus}:\nТемпература:{temperature}\nДавление:{pressure}\nОписание:{description}\nСкорость ветра:{wind}"


print(result)