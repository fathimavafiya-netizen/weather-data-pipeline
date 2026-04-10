import requests
import sqlite3
from datetime import datetime

# 🔑 Replace with your REAL API key
API_KEY = "8a9ef863af84e31c5ab8abf4311f631d"

# 🌴 14 districts of Kerala
cities = [
    "Thiruvananthapuram",
    "Kollam",
    "Pathanamthitta",
    "Alappuzha",
    "Kottayam",
    "Idukki",
    "Ernakulam",
    "Thrissur",
    "Palakkad",
    "Malappuram",
    "Kozhikode",
    "Kalpetta",
    "Kannur",
    "Kasaragod"
]

# 🗄️ Connect to database
conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

success_count = 0

for CITY in cities:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()

        # ❌ Handle API error
        if data.get("cod") != 200:
            print(f"❌ Error for {CITY}: {data}")
            continue

        # ✅ Extract data
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        # ✅ Insert into DB
        cursor.execute("""
        INSERT INTO weather (city, temperature, humidity, description, timestamp)
        VALUES (?, ?, ?, ?, ?)
        """, (CITY, temperature, humidity, description, str(datetime.now())))

        print(f"✅ Data inserted for {CITY}")
        success_count += 1

    except Exception as e:
        print(f"⚠️ Exception for {CITY}: {e}")

# 💾 Save changes
conn.commit()
conn.close()

# 🎯 Final output
print(f"\n🎉 Completed! {success_count}/{len(cities)} cities inserted successfully.")