import pandas as pd 
import sqlite3

def csv_clean():
        conn = sqlite3.connect("Weather_data.db")
        cursor = conn.cursor()

        df = pd.read_csv("Past_weather.csv")

        df.insert(0, 'ID', range(1, len(df) + 1))

        df = df.rename(columns = {"date":"Date","city":"City","temp":"Temperature (°C)","wind_speed":"Wind Speed (km/h)"})

        df['City'] = df['City'].replace({
            'Delhii': 'Delhi',
            'Mumbay': 'Mumbai',
            'Kolkataa': 'Kolkata'
        })

        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

        df['Wind Speed (km/h)'] = pd.to_numeric(df['Wind Speed (km/h)'], errors='coerce')

        df['Temperature (°C)'] = pd.to_numeric(df['Temperature (°C)'], errors='coerce')

        df['Temperature (°C)'].fillna(df['Temperature (°C)'].mean(), inplace=True)

        df['Wind Speed (km/h)'].fillna(df['Wind Speed (km/h)'].mean(), inplace=True)

        df.drop_duplicates(inplace=True)

        df.to_sql("Weather",conn,if_exists='replace',index = False)
        conn.close()





