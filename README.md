# Weather App with Live OpenWeather API

## Project Description
A Python-based Weather App that fetches live weather information for different cities using the OpenWeather API.

## Features
- Fetches live weather information.
- Displays temperature in Celsius.
- Shows humidity and weather conditions.
- Displays wind speed.
- Stores weather details in SQLite database.
- Displays previously saved weather history.

## Technologies Used
- Python
- Requests
- OpenWeather API
- SQLite Database
- JSON

## Project Files
- main.py
- weather.py
- database.py
- requirements.txt

## How to Run

1. Install dependencies:

   pip install -r requirements.txt

2. Set your OpenWeather API key in PowerShell:

   $env:OPENWEATHER_API_KEY="YOUR_API_KEY"

3. Run the application:

   python main.py

4. Enter a city name to view weather details.

## Database
Weather details are stored in the SQLite database named `weather.db`.

## Output
Displays live weather reports and saves weather history in the SQLite database.

## Author
Python Project – Weather App