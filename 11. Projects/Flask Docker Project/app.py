
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello, Docker!</h1>
    <h2>Welcome to My Flask Application</h2>
    <p>My first Flask application running inside a Docker container.</p>
    """

@app.route("/about")
def about():
    return "<h1>This is my Docker Flask Project</h1>"

@app.route("/health")
def health():
    return {"status": "Healthy"}

import mysql.connector

db = mysql.connector.connect(
    host="mysql-container",
    user="root",
    password="root123",
    database="mysqldb",
    port=3306
)    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
