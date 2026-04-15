import random
from dotenv import load_dotenv
import os

api_key = os.getenv("API_KEY")

class City:
    def __init__(self, cityName, cityCountry):
        self.cityName = cityName
        self.cityCountry = cityCountry

    def __str__(self):
        return f"{self.cityName}, {self.cityCountry}"

class WeatherRecord:
    def __init__(self, temp, condition, humidity):
        self.temp = temp
        self.condition = condition
        self.humidity = humidity

    def __str__(self):
        return f"Temp: {self.temp}, Condition: {self.condition}, Humidity: {self.humidity}"
    
class WeatherTracker:
    def __init__(self):
        self.weather_dictionary = {} #{} = an empty dictionary

    def update_weather(self, city):
        conditions = ["Clear", "Cloudy", "Sunny", "Rain", "Hail", "Snow"]    
        self.weather_dictionary[city] = WeatherRecord( #create a key called 'city' assigned to a value (an object called weather record) 
            temp=random.randint(0, 35),
            condition=random.choice(conditions),
            humidity=random.randint(10,100),
        )

#read up on dictionaries

    def add_cities(self, *cities):
        for city in cities:
            self.update_weather(city)

    def list_cities(self):
        for city, WeatherRecord in self.weather_dictionary.items():
            print(f"{city}: {WeatherRecord}")

    
vienna = City('Vienna', 'Austria')
london = City('London', 'UK')


tracker = WeatherTracker()
tracker.add_cities(vienna, london)
tracker.list_cities()

# list_cities is necessary to view any of the data - it prints the items in weather_record
# add_cities is what runs update_weather (which is the method that adds the random data) - 
# it loops through the cities and runs update weather on them.
# update_weather - I read this as 'take the city passed in (via add_cities below) and assign 
# its (empty at initialisation) values the following values' - so that city's temp takes the 
# random temp, etc etc.
