import requests

apikey = "f111b39a2fbe55b70d9795d26920b88a"
cidade = "Palmas"
link = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={apikey}&units=metric"

response = requests.get(link)
infos = response.json()

name = infos["name"]
weather = infos["weather"][0]["main"]
description = infos["weather"][0]["description"]
temp = infos["main"]["temp"]
tempMax = infos["main"]["temp_max"]
tempMin = infos["main"]["temp_min"]
feels_like = infos["main"]["feels_like"]
humidity = infos["main"]["humidity"]

print(name)


#{'coord': {'lon': -48.3603, 'lat': -10.2128}
#'weather': [{'id': 803, 'main': 'Clouds', 'description': 'broken clouds', 'icon': '04n'}]
#'base': 'stations', 'main': {'temp': 25.93, 'feels_like': 26.9, 'temp_min': 25.93,
#       'temp_max': 25.93, 'pressure': 1011, 'humidity': 89, 'sea_level': 1011, 'grnd_level': 976},
#       'visibility': 10000, 'wind': {'speed': 1.03, 'deg': 0}, 'clouds': {'all': 75}, 'dt': 1736649551,
#       'sys': {'type': 1, 'id': 8419, 'country': 'BR', 'sunrise': 1736586065, 'sunset': 1736631681},
#       'timezone': -10800, 'id': 3474574, 'name': 'Palmas', 'cod': 200}


