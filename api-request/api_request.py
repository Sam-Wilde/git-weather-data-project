import requests

api_url = "api url"

def fetch_data():
    print ("Fetching weather data from weatherstack")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return(response.json())

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise

#fetch_data()

def mock_fetch_data():

    return{'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 
        'localtime': '2025-08-04 08:28', 'localtime_epoch': 1754296080, 'utc_offset': '-4.0'}, 'current': {'observation_time': '12:28 PM', 'temperature': 21, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png'], 'weather_descriptions': ['Sunny'],
         'astro': {'sunrise': '05:56 AM', 'sunset': '08:08 PM', 'moonrise': '05:06 PM', 'moonset': '12:54 AM', 'moon_phase': 'Waxing Gibbous', 'moon_illumination': 73}, 'air_quality': {'co': '569.8', 'no2': '10.36', 'o3': '149', 'so2': '7.585', 'pm2_5': '44.4', 'pm10': '45.14', 'us-epa-index': '3', 'gb-defra-index': '3'},
           'wind_speed': 5, 'wind_degree': 319, 'wind_dir': 'NW', 'pressure': 1022, 'precip': 0, 'humidity': 63, 'cloudcover': 0, 'feelslike': 21, 'uv_index': 1, 'visibility': 14, 'is_day': 'yes'}}



