from mcp.server.fastmcp import FastMCP
import requests
import os
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("Weather Server ")

api_key = os.getenv("OPENWEATHER_API_KEY")


@mcp.tool(description="""
    Get the current weather information for a specified city.

    This tool retrieves real-time weather data using the OpenWeatherMap API.

    Input:
    - city: Name of the city for which current weather information is required.

    Returns:
    - City name and country
    - Current temperature in Celsius
    - Feels-like temperature
    - Weather condition (e.g., sunny, cloudy, rainy)
    - Weather description
    - Humidity percentage
    - Atmospheric pressure
    - Wind speed
    - Visibility

    Use this tool whenever the user asks about current weather conditions
    in a particular city.
    """)
def get_current_weather(city: str):

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return data

    return {
        "city": city,
        "temperature_c": data["main"]["temp"],
        "feels_like_c": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "Wind_speed": data["wind"]["speed"],
    }


@mcp.tool(description="""
            Get the weather forecast for a specified city.
        
            This tool retrieves forecast information using the OpenWeatherMap API
            to help users understand upcoming weather conditions.
        
            Input:
            - city: Name of the city for which the weather forecast is required.
        
            Returns:
            - Forecast date and time
            - Expected temperature
            - Feels-like temperature
            - Weather condition and description
            - Humidity percentage
            - Wind speed
            - Atmospheric pressure
        
            Use this tool whenever the user asks about future weather conditions,
            upcoming rain, temperature changes, or weather forecasts for a city.
        
            """)
def get_forcast(city: str):

    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"q": city, "appid": api_key, "units": "metric"}

    response = requests.get(url, params=params)

    data = response.json()
    forecast_data = []

    for item in data["list"][:5]:

        forecast_data.append(
            {
                "temperature": item["main"]["temp"],
                "weather": item["weather"][0]["description"],
                "date-time": item["dt_txt"],
            }
        )

    return {"city": city, "forecast data ": forecast_data}


if __name__ == "__main__":
    mcp.run(transport="stdio")


# # print(get_current_weather("pune"))
# print(get_forcast("pune"))
