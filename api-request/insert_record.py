from api_request import mock_data
import psycopg2
from datetime import datetime
def connect_to_db():
  print("Connecting to the PosgreSQL database...")
  try:
    conn = psycopg2.connect(
      host = "localhost",
      port = 5000,
      dbname = 'weather_db',
      user = 'difa',
      password = 'difa1234'
    )
    return conn
  except psycopg.Error as e:
    print(f"Database connection failed : {e}")
    raise
  
def create_table(conn):
  print("Creating table if not exist...")
  try :
    cursor = conn.cursor()
    cursor.execute(
      """
      CREATE SCHEMA IF NOT EXISTs dev;
      CREATE TABLE IF NOT EXISTs dev.raw_weather_data(
        id SERIAL PRIMARY KEY,
        city TEXT,
        temperature FLOAT,
        weather_description TEXT,
        wind_speed FLOAT,
        time TIMESTAMP,
        inserted_at TIMESTAMP DEFAULT NOW(),
        utc_offset TEXT
      );
      """
    )
    conn.commit()
    print("table was created")
  except psycopg2.Error as e:
    print(f"Failed to create table")
    raise
def insert_record(conn, data):
  print("Inserting data into the database...")
  try:
    location = data['location']
    weather = data['current']
    cursor = conn.cursor()
    cursor.execute("""
                   INSERT INTO dev.raw_weather_data(
                     city,
                     temperature,
                     weather_description,
                     wind_speed,
                     time,
                     inserted_at,
                     utc_offset
                   ) VALUES (%s, %s, %s, %s, %s, %s, %s)
                   """, (
                     location['name'],
                     weather['temperature'],
                     weather['weather_descriptions'][0],
                     weather['wind_speed'],
                     datetime.now(),
                     location['localtime'],
                     location['utc_offset'] 
                   ))
    conn.commit()
    print("Insert data successfully")
  except psycopg2.Error as e:
    print(f"Insert data failed : {e}")
    raise

def main():
  try:
    data = mock_data()
    conn = connect_to_db()
    create_table(conn)
    insert_record(conn, data)
  except Exception as e:
    print(f'An Error occured duric excecution : {e}')
  finally:
    if 'conn' in locals():
      conn.close()
      print("Database connection closed")
    
    
    

    