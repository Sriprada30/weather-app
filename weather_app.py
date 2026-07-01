import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")
user_input = input("Enter a city name:")
response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}')
if response.status_code == 200:
    weather = response.json()['weather'][0]['description']
    temperature = response.json()['main']['temp'] 
    print(weather,temperature)
else:
    print('Please enter a valid city name')