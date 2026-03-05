#methods for the database

#importation of the required modules
import mysql.connector
import datetime


#creating a connection to the mysql server
db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Lun@.t1c")


#cursor object
c = db.cursor()

try:
    c.execute("CREATE DATABASE url_db")

except:
    print("database either couldn't be made or already exists")

try:
    url_tble_create = """CREATE TABLE url_db.url_tble (
    urlid VARCHAR(4) NOT NULL,
    oldLink VARCHAR(150) NOT NULL,
    expDate DATE NULL
    PRIMARY KEY (urlid))"""

    c.execute(url_tble_create)

except:
    print("table either couldn't be made or already exists")