"""
You will need to visit https://api.nasa.gov/ and get a free API key
You will need to create the files:
    1) .env
    2) .gitignore
You will need to install:
    1) pip install python-dotenv
    2) pip install requests
    To use your environment variable:
    from dotenv import load_dotenv
    load_dotenv()
    os.getenv("SECRET_KEY")
"""

import requests
import main_functions
from dotenv import load_dotenv
import os
load_dotenv()

# NASA's API url
url = "https://api.nasa.gov/planetary/apod?api_key="

api_key = os.getenv("NASA_KEY")  # Get your API key from the .env file

final_url = url + api_key  # Create the final URL

response = requests.get(final_url)  # Make a GET request to the API
data = response.json()  # Parse the JSON response   
print(type(data))  # Print the data
print(data.keys())  # Print the response keys
print(data["title"])  # Print the data
print(data["date"])  # Print the data
print(data["explanation"])  # Print the data
print(data["url"])  # Print the data




