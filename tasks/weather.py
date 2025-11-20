# tasks/weather.py

import requests

API_KEY = "your_openweathermap_api_key"   # Replace with your OpenWeatherMap API key

def get_weather(city):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if data.get("cod") != 200:
            return "City not found or invalid response from weather service."

        temp = data['main']['temp']
        condition = data['weather'][0]['description'].capitalize()
        humidity = data['main']['humidity']
        wind = data['wind']['speed']

        report = (
            f"The weather in {city} is currently {condition} with a temperature of {temp}°C. "
            f"Humidity is {humidity}% and wind speed is {wind} meters per second."
        )
        return report

    except Exception as e:
        return f"Failed to retrieve weather data due to: {e}"