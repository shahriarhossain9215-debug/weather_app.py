import requests

# Replace with your OpenWeatherMap API key
API_KEY = 'YOUR_API_KEY_HERE'  # Get this from openweathermap.org
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'

def get_weather(city):
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'  # Use 'imperial' for Fahrenheit
    }
    response = requests.get(BASE_URL, params=params)
    
    if response.status_code == 200:
        data = response.json()
        weather = data['weather'][0]['description']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        print(f"Weather in {city}: {weather.capitalize()}")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
    else:
        print("City not found or API error. Try again.")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)