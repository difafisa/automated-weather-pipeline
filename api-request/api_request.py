import os
import requests
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('WEATHERSTACK_API_KEY')
if not api_key:
  raise ValueError("API tidak ditemukan")

def fetch_data(city: str):
  try:
    base_url =  'http://api.weatherstack.com/current'
    url = f"{base_url}?access_key={api_key}&query={city}"
    response = requests.get(url)
    response.raise_for_status()
    print("API response receive successfully")
    data = response.json()
    return data
  except Exception as e:
    print(e)
    return None
  
def mock_data():
  return {'request': {'type': 'City', 'query': 'Malang, Indonesia', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'Malang', 'country': 'Indonesia', 'region': 'East Java', 'lat': '-7.980', 'lon': '112.630', 'timezone_id': 'Asia/Jakarta', 'localtime': '2025-09-09 08:08', 'localtime_epoch': 1757405280, 'utc_offset': '7.0'}, 'current': {'observation_time': '01:08 AM', 'temperature': 23, 'weather_code': 176, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0009_light_rain_showers.png'], 'weather_descriptions': ['Patchy rain nearby'], 'astro': {'sunrise': '05:27 AM', 'sunset': '05:28 PM', 'moonrise': '06:53 PM', 'moonset': '06:23 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 98}, 'air_quality': {'co': '519.85', 'no2': '14.06', 'o3': '46', 'so2': '5.735', 'pm2_5': '32.005', 'pm10': '34.965', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 6, 'wind_degree': 178, 'wind_dir': 'S', 'pressure': 1014, 'precip': 0, 'humidity': 86, 'cloudcover': 70, 'feelslike': 25, 'uv_index': 3, 'visibility': 10, 'is_day': 'yes'}}
if __name__ == "__main__":
  kota = "Malang"
  cuaca = fetch_data(kota)
  print(cuaca)
