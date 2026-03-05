#methods for the database

#importation of the required modules
import mysql.connector
import datetime


#creating a connection to the mysql server
db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Lun@.t1c",
    database="url_db")


#cursor object
c = db.cursor()


#add statement to allow easy insertion
url_insert = """INSERT INTO url_tble(
    urlid,
    oldLink,
    expDate)
    VALUES (%s, %s, DATE_ADD(CURDATE(), INTERVAL 3 MONTH))"""

#select statement that brings in all columns
url_select = """SELECT * FROM url_tble"""

#delete statement for when a link expires
url_delete = """DELETE FROM url_tble WHERE expDate = CURDATE()"""

#close the gates
db.close()