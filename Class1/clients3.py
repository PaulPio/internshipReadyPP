import streamlit as st
import requests
import pandas as pd

import plotly.express as px #import plotly express library as px

import numpy as np

st.set_page_config(page_title="Cars Information", layout="wide") # Set the page configuration
st.title("Cars Information") # Set the title of the app

st.header("Cars Data from Flask API") # Set the header of the app

st.sidebar.title("Cars Data Options") # Set the title of the sidebar

uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv") # Create a file uploader in the sidebar
st.sidebar.info("If no CSV file is uploaded, data will be fetched from the Flask API") # Info message in the sidebar


st.success("I worked ")

st.warning("Almost there, Try again!")


base_url = "http://127.0.0.1:5002/cars/" # Base URL of the Flask API
if uploaded_file is not None: # If a file is uploaded
    df = pd.read_csv(uploaded_file) # Read the uploaded CSV file into a Data
else:
    df = pd.read_csv("Class1/cars.csv") # Read the default CSV file into a DataFrame


tab1, tab2, tab3, tab4 = st.tabs([
    "Raw Data", "Car Makes", "Car Body Types", "Car Prices"]) # Create tabs for different visualizations
with tab1: # Raw Data tab
    st.write("Raw data from Flask API")
    response = requests.get(base_url) # Fetch data from the Flask API
    st.dataframe(df) # Display the DataFrame as a table
    st.write("Descriptive Statistics")
    st.dataframe(df.describe()) # Display the descriptive statistics of the DataFrame

with tab2: # Car Makes tab
    st.write("Unique Car Makes from Flask API")
    response = requests.get(base_url + "makes") # Fetch unique car makes from the Flask API
    if response.status_code == 200:
        car_makes = response.json() # Parse the JSON response
        st.dataframe(pd.DataFrame(car_makes, columns=["Car Makes"])) # Display the list of unique car makes
        #st.write(car_makes) # Display the list of unique car makes
    else:
        st.error("Failed to fetch data from the API")

with tab3: # Car Body Types tab
    st.write("Unique Car Body Types from Flask API")
    response = requests.get(base_url + "bodies") # Fetch unique car body types from the Flask API
    if response.status_code == 200:
        car_bodies = response.json() # Parse the JSON response
        st.dataframe(pd.DataFrame(car_bodies, columns=["Car Body Types"])) # Display the list of unique car body types
        #st.write(car_bodies) # Display the list of unique car body types
    else:
        st.error("Failed to fetch data from the API")

with tab4: # Car Prices tab
    st.write("Unique Car Body Types from Flask API")
    response = requests.get(base_url + "prices") # Fetch unique car body types from the Flask API
    if response.status_code == 200:
        prices = response.json() # Parse the JSON response
        st.dataframe(pd.DataFrame(prices, columns=["CarName", "price"], )) # Display the list of Car names and prices
        #st.write(car_bodies) # Display the list of unique car body types
    else:
        st.error("Failed to fetch data from the API")
