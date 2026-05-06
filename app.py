from flask import Flask
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="myappmysql123.mysql.database.azure.com",
    user="adminuser",
    password="AzurePass1234!",
    database="myappdb",
    ssl_ca="/etc/ssl/certs/ca-certificates.crt"
)

@app.route("/")
def home():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    return str(cursor.fetchall())

app.run(host="0.0.0.0", port=5000)
