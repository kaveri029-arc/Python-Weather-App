
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found. Please try another city.")
            return None

        if response.status_code == 401:
            print("Invalid API key. Please check your key.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print("Network error:", error)
        return None


def show_weather(data):
    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("\n------ WEATHER REPORT ------")
    print("City:", data.get("name", "Unknown"))
    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Forecast:", weather.get("description", "N/A"))
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")
    print("---------------------------")


def main():
    print("WELCOME TO WEATHER APP")

    while True:
        city = input("\nEnter city name (or press Enter to exit): ").strip()

        if not city:
            print("Thank you for using Weather App!")
            break

        data = get_weather(city)

        if data:
            show_weather(data)


if __name__ == "__main__":
    main()
