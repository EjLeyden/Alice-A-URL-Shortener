import string
import random
import mysql

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Lun@.t1c",
    database="url_db")

cursor = db.cursor(buffered=True)

#function to generate the code
def generateCode():

    characters = string.ascii_letters + string.digits

    while True:
        code = ''.join(random.choices(characters, k=4))

        check_query = "SELECT urlid FROM url_tble WHERE urlid = %s"
        cursor.execute(check_query, (code,))
        result = cursor.fetchone()

        if not result:
            return code



# in console test to see if the logic works
"""codes = []

while(True):
    #user brings a link to be stored
    print("enter a link")
    url = input()

    #a new code is generated for the url
    newcode = generateCode()

    #a while loop is used to check if the code is still currently being used
    while any(newcode == i[1] for i in codes):
        newcode = generateCode
    
    #after all checks is added
    codes.append([url, newcode])

    print(f"{url} code is now alice.com/{newcode}")

    print("Again? y/n")
    again = input()
    if again != ("y"):
        break"""