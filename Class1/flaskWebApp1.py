from flask import Flask

app = Flask(__name__) # Flask app instance

@app.route("/") # Root route
def index():
    return ("<h1>Welcome to Internship Ready\n"
            "Fall 2025</h1>")


@app.route("/aboutUs/<string:name>") # About route
def aboutUs(name):
    return (f"<h1>Hi, my name is {name} and I am "
    f"a student in CIS 3950</h1>")



if __name__ == "__main__":
    app.run(debug = True, port = 5000) # Start the Flask app on port 5000