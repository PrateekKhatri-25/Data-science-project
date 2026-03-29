import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

API_KEY = "4d8fb5b93d4af21d66a2948710284366"
CITY = "Jaipur"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

weather_list = []

for item in data['list']:
    weather_list.append({
        "datetime": item['dt_txt'],
        "temp": item['main']['temp'],
        "humidity": item['main']['humidity'],
        "wind_speed": item['wind']['speed']
    })

df = pd.DataFrame(weather_list)

df['datetime'] = pd.to_datetime(df['datetime'])

# Plot Temperature
plt.figure()
plt.plot(df['datetime'], df['temp'])
plt.title("Temperature Trend")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.show()

# Plot Humidity
plt.figure()
plt.plot(df['datetime'], df['humidity'])
plt.title("Humidity Trend")
plt.xlabel("Time")
plt.ylabel("Humidity (%)")
plt.xticks(rotation=45)
plt.show()