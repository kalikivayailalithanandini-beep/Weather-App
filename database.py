import sqlite3

def connect_db():
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature REAL,
            humidity INTEGER,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_weather(weather):
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO weather_history
        (city, temperature, humidity, description)
        VALUES (?, ?, ?, ?)
    """, (
        weather["city"],
        weather["temperature"],
        weather["humidity"],
        weather["description"]
    ))

    conn.commit()
    conn.close()

def view_weather():
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM weather_history")
    records = cursor.fetchall()

    print("\n----- WEATHER HISTORY -----")

    for record in records:
        print(record)

    conn.close()