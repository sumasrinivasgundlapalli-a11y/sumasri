import requests
import json

API_KEY = "3861a7939d6a2c1441b47e99a3d6a939"

def get_weather(city):
    if city.strip() == "":
        print("Error: City name cannot be empty.")
        return

    url ="fhttps://api.openweathermap.org/data/2.5/weather?q=Hyderabad&appid=3861a7939d6a2c1441b47e99a3d6a939&units=metric"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if response.status_code == 200:
            temperature_c = data["main"]["temp"]
            temperature_f = (temperature_c * 9/5) + 32
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            print("\nWeather Details")
            print("----------------")
            print("City:", data["name"])
            print("Temperature:", round(temperature_c, 2), "°C")
            print("Temperature:", round(temperature_f, 2), "°F")
            print("Humidity:", humidity, "%")
            print("Condition:", condition.title())
            print("Wind Speed:", wind_speed, "m/s")

        elif response.status_code == 404:
            print("Error: City not found.")

        elif response.status_code == 401:
            print("Error: Invalid API key.")

        else:
            print("Error: Unable to fetch weather data.")

    except requests.exceptions.Timeout:
        print("Error: Network timeout. Try again later.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")

    except Exception as e:
        print("Unexpected error:", e)

city_name = input("Enter city name: ")
get_weather(city_name)