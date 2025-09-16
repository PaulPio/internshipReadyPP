import streamlit as st #import streamlit library as st

import pandas as pd

import plotly.express as px #import plotly express library as px

import numpy 

st.set_page_config(page_title="Water Quality Dashboard", layout="wide") # Set the page configuration

st.title("Water Quality Dashboard") # Set the title of the app   

st.header("CIS 3590 - Intership Ready software Development") # Set the header of the app

st.sidebar.title("File Upload") # Set the title of the sidebar

uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv") # Create a file uploader in the sidebar

st.sidebar.info("If no CSV file is uploaded, a default one will be used") # 

st.success("I worked ")

st.warning("Almost there, Try again!")


if uploaded_file is not None: # If a file is uploaded
    df = pd.read_csv(uploaded_file) # Read the uploaded CSV file into a Data
else:
    df = pd.read_csv("biscayne_bay_dataset_oct_2021-1.csv") # Read the default CSV file into a DataFrame


st.divider()

tables, scatterPlot, maps, threedPlot = st.tabs([
    "Tables", "Scatter Plot", "Maps", "3D Plot"]) # Create tabs for different visualizations   

with tables: # Tables tab
    st.write("Raw data")
    st.dataframe(df) # Display the DataFrame as a table
    st.write("Descriptive Statistics")
    st.dataframe(df.describe()) # Display the descriptive statistics of the DataFrame


with scatterPlot: # Scatter Plot tab
    st.write("Correlation")
    fig1 = px.scatter(df,
                      x="Temperature (C)",
                      y="Total Water Column (m)",
                      color = "pH") # Create a scatter plot using Plotly Express
    
    st.plotly_chart(fig1) # Display the scatter plot in the app


with maps: # Maps tab
    st.write("Maps")
    fig2 = px.scatter_mapbox(df,
                             lat="latitude",
                             lon="longitude",
                             mapbox_style="open-street-map",
                             zoom=17,
                             color = "Temperature (C)",
                             hover_data=df) # Create a scatter mapbox plot using Plotly Express
    
st.plotly_chart(fig2) # Display the scatter mapbox plot in the app

with threedPlot: # 3D Plot tab
    st.write("3D Plot")
    fig3 = px.scatter_3d(df,
                         x="longitude",
                         y="latitude",
                         z="Total Water Column (m)",
                         color = "Temperature (C)") # Create a 3D scatter plot using Plotly Express
    
    fig3.update_scenes(zaxis_autorange="reversed") # Reverse the z-axis in the 3D plot
    
    st.plotly_chart(fig3) # Display the 3D scatter plot in the app
