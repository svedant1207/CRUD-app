import json
from urllib.request import urlopen

api_key = "314e6af8626c0ccdfbbfa47bb20b633e"

# geolocation
city_name = input("Enter city name: ")

# ❌ MISTAKE (missing '&' before appid in original)
# geo = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}appid={api_key}"

# ✅ FIXED
geo = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&appid={api_key}"

with urlopen(geo) as g:
    geo_data = json.loads(g.read())
    
if not geo_data:
    print("City not found!")
    exit()
    
lat = geo_data[0]['lat']
lon = geo_data[0]['lon']

url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}"

with urlopen(url) as r:
    weather_data = json.loads(r.read())

print(json.dumps(weather_data, indent=2))