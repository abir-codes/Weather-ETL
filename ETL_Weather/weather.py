import sqlite3
import requests
from datetime import datetime
from prefect import task

@task
def api_call():     
    conn = sqlite3.connect("Weather_data.db")
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS daily (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        city TEXT NOT NULL,
        date TEXT NOT NULL,
        temp INTEGER,
        wind_speed INTEGER
    )
    """
    cursor.execute(query)
    conn.commit()

    cities = [
        {"name": "Delhi", "lat": 28.61, "lon": 77.23},
        {"name": "Mumbai", "lat": 19.07, "lon": 72.87},
        {"name": "Kolkata", "lat": 22.57, "lon": 88.36},
        {"name": "Chennai", "lat": 13.08, "lon": 80.27},
        {"name": "Bengaluru", "lat": 12.97, "lon": 77.59}
    ]

    for city in cities:
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={city['lat']}&longitude={city['lon']}"
            f"&current=temperature_2m,wind_speed_10m"
            f"&timezone=auto"
        )
        response = requests.get(url)
        results = response.json()

        if "current" in results:
            temp = results["current"].get("temperature_2m")
            wind_speed = results["current"].get("wind_speed_10m")
        else:
            print(f"Error: Missing 'current' data for {city['name']}.\nResponse: {results}")
            temp = None
            wind_speed = None

        city_name = city["name"]
        date = datetime.today().date()

        query = "INSERT INTO daily(city, date, temp, wind_speed) VALUES (?, ?, ?, ?)"
        cursor.execute(query, (city_name, date, temp, wind_speed))
        conn.commit()

    conn.close()







