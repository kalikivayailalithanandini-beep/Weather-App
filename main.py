from weather import get_weather
from database import connect_db, save_weather, view_weather


def main():

    connect_db()

    print("\n================================")
    print("          WEATHER APP")
    print("================================")

    while True:

        city = input("\nEnter city name (or exit): ")

        if city.lower() == "exit":
            print("\nThank you for using Weather App!")
            break

        weather = get_weather(city)

        if weather:

            print("\n---------- WEATHER REPORT ----------")
            print("City:", weather["city"])
            print("Temperature:", weather["temperature"], "°C")
            print("Humidity:", weather["humidity"], "%")
            print("Weather:", weather["description"])
            print("Wind Speed:", weather["wind"], "m/s")
            print("-----------------------------------")

            save_weather(weather)

            print("Weather details saved to database!")

    # Display saved weather records
    view_weather()


if __name__ == "__main__":
    main()