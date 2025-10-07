from flask import Flask, jsonify, request
import pandas as pd
import streamlit

app = Flask(__name__) # Flask app instance

df = pd.read_csv("Class1/cars.csv") # Load the Iris dataset

#print(df.head()) # Print the first few rows of the dataset

@app.route("/") # Root route , declarator
def index():
    return jsonify ({
        "routes": {
            "/cars": "First 10 rows of the cars dataset",
            "/cars/makes": "List of unique car makes",
            "/cars/bodies": "List of unique car body types",
            "/cars/prices": "First 10 rows showing car name & price"
        }
    })


@app.route("/cars") # Cars route
def cars():
    return jsonify(
        df.head(10).to_dict(orient="records") # Return the first 10 rows of the dataset as JSON, 
        # to_dict(orient="records" converts DataFrame to list of dictionaries    
    )  

@app.route("/cars/makes") # Unique car makes route
def car_makes():
    return jsonify(
        df["CarName"].str.split().str[0].unique().tolist() # Return a list of unique car makes
    )
@app.route("/cars/bodies") # Unique car body types route
def car_bodies():
    return jsonify(
        df["carbody"].unique().tolist() # Return a list of unique car body types
    )

@app.route("/cars/prices") # Car names and prices route
def car_prices():   
    return jsonify(
        df[["CarName", "price"]].head(10).to_dict(orient="records") # Return the first 10 rows showing car name and price
    )


if __name__ == "__main__":
    app.run(debug = True, port = 5002) # Start the Flask app on port 5002