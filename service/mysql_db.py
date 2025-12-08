import mysql.connector
from mysql.connector import Error

def create_record(data):
    print(data)
    try:
        conn = mysql.connector.connect(
            host= 'localhost', #127.0.0. jeżeli nie ma adresu z zew. sieci bazy
            user='root',
            password='bartczak1',
            database='weather_db'
        )
        if not conn.is_connected():
            raise Error('Nie połączono')

        cur = conn.cursor(dictionary=True)
        #funkcja do zapisania w sql
        sql = """ 
            INSERT INTO records (
            temp_in_c, temp_feels_like_in_c,pressure,humidity,weather_desc,clouds,place,wind_km_h,cloudiness,created) 
            VALUES 
            (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW()); """
        variables = (
            data['temp_in_c'],
            data['temp_feels_like_in_c'],
            data['pressure'],
            data['humidity'],
            data['description'],
            data['clouds'],
            data['place'],
            data['wind_km_h'],
            data['cloudiness']
        )

        cur.execute(sql, variables) # funkcja do zapisania w sql
        conn.commit() # zatwierdzenie funkcji do sql
        print('Zapisano do SQL')

    except Error as e:
        print(e)
    finally:
        conn.close()
        cur.close()


def get_employees():
    try:
        conn = mysql.connector.connect(
            host= 'localhost', #127.0.0. jeżeli nie ma adresu z zew. sieci bazy
            user='root',
            password='bartczak1',
            database='cwiczenia_db'
        )
        if conn.is_connected():
            print('Nawiązano połączenie')
        else:
            raise Error('Nie połączono')

        cur = conn.cursor(dictionary=True)
        cur.execute('SELECT * FROM employees')
        result = cur.fetchall()
        return result

    except Error as e:
        print(e)
    finally:
        conn.close()
        cur.close()
def get_records():
    try:
        conn = mysql.connector.connect(
            host= 'localhost', #127.0.0. jeżeli nie ma adresu z zew. sieci bazy
            user='root',
            password='bartczak1',
            database='weather_db'
        )
        if conn.is_connected():
            print('Nawiązano połączenie')
        else:
            raise Error('Nie połączono')

        cur = conn.cursor(dictionary=True)
        cur.execute('SELECT * FROM records ORDER BY created ASC')
        result = cur.fetchall()
        return result

    except Error as e:
        print(e)
    finally:
        conn.close()
        cur.close()

# records = get_records()
# print(records)

# data = get_employees()
# for x in data:
#     print(f'{x.get('first_name')} {x.get('last_name')}')

