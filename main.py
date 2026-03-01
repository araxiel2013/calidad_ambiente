import requests
import pandas  as pd
from datetime import datetime
from db.saveData import insert_many
from db.connection import connect_to_db

def extract_air_data_by_lat_lon(lat, lon):
    connect_to_db()
    url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&hourly=pm10,pm2_5&timezone=America/Bogota"
    response = requests.get(url)
    print(response.status_code)
    data = response.json()

    if (response.status_code < 400):
        return data   
    return{"error": f"Failed to retrieve data. Status code: {response.status_code}"}
      
def clean_air_data(data):
    
    if "error" in data:
        print(data["error"])
        return None
    
    hourly_data = data["hourly"]

    df = pd.DataFrame(hourly_data)

    df['city']= "New York"
    df['captured'] = datetime.fromisoformat(datetime.now().isoformat())
    df["health_alert"] = df['pm2_5'].apply(lambda pollutions: "Unhealthy" if pollutions > 25 else "Good")
    df["date_time"] = df["time"].apply(lambda time: datetime.fromisoformat(f"{time}:00.000000" if isinstance(time, str) else datetime.now()))

    return df.to_dict('records')

res = extract_air_data_by_lat_lon(40.7128, -74.0060)  
data = clean_air_data(res)
if data is None:
    print("Failed to clean air data.")
#else:
   # insert_many("cities", data)