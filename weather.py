from dotenv import load_dotenv
from pprint import pprint
import os
import requests

load_dotenv()

def get_current_weather(city):
    request_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "appid": os.getenv("API_KEY"),
        "q": city,
        "units": "imperial",
    }
    weather_data = requests.get(request_url, params=params, timeout=10).json()
    return weather_data
if __name__ == "__main__":
    print("\n get_current_weather() function output:")
    city = input("Enter a city name: ")
    # check for empty string
    if not bool(city.strip()):
        city = "New York"
        
    
    
    weather_data = get_current_weather(city)
    print("\n")
    
    pprint(weather_data)