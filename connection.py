import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Faizan@38518",
    database="Meridian_Parking"
)



if db.is_connected():
    print("Database Connected Successfully!")

cursor = db.cursor()


