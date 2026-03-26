from flask import Flask
import pymysql




app = Flask(__name__)



@app.route('/')
def home():
    return 'Hello, Flask! in docker'

@app.route('/insert_data')
def insert_data():
    #connect to the database
    connection = pymysql.connect(
        host='mysql_container',  # Use the service name defined in docker-compose.yml 
        user='root',
        password='demopassword',
        database='demodb'
    )
    cursor = connection.cursor()

    insert_query = "INSERT INTO users (city, temp) VALUES (%s, %s)"  

    data = ('New York', 25)  # Example data to insert

    cursor.execute(insert_query, data)
    connection.commit()

    cursor.close()
    connection.close()
    return 'Data inserted successfully!'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

