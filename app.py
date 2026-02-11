from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from datetime import datetime, time, timedelta

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})

# Helper to convert non-serializable fields
def serialize_row(row):
    for key, value in row.items():  
        if isinstance(value, (datetime, time, timedelta)):
            row[key] = str(value)
    return row

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='1234s',
        database='intercity_db'
    )

@app.route('/')
def home():
    return 'Intercity Train Booking API is running!'


@app.route('/api/stationName', methods=['GET'])
def get_station_names():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute('SELECT station_name FROM station')
        station_names = cursor.fetchall()
        return jsonify(station_names)
    finally:
        cursor.close()
        conn.close()


@app.route('/api/passengerDetail', methods=['POST'])
def passenger_details():
    data = request.get_json()
    name = data.get('name')
    age = int(data.get('age'))
    gender = data.get('gender')
    berth = data.get('berth')

    query = """INSERT INTO passenger(pass_name, pass_age, gender, berth_preference)
               VALUES (%s, %s, %s, %s)"""
    
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, (name, age, gender, berth))
        conn.commit()
        return jsonify({"message": "Passenger received"}), 200
    except Exception as e:
        conn.rollback()
        print("Error in inserting data", e)
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()


@app.route('/api/searchTrains', methods=['POST'])
def search_trains():
    data = request.get_json()
    start_station = data['start_station_name']
    end_station = data['end_station_name']
    journey_date = data['journey_date']

    query = """
        SELECT 
            t.train_id,
            t.train_name,
            t.runs_on,
            r.route_name,
            ss.station_name AS start_station,
            es.station_name AS end_station,
            rs_start.arr_time AS start_arrival_time,
            rs_start.dep_time AS start_departure_time,
            rs_end.arr_time AS end_arrival_time,
            rs_end.dep_time AS end_departure_time,
            (rs_end.dis_from_start - rs_start.dis_from_start) AS distance
        FROM
            route_station rs_start
        JOIN 
            route_station rs_end 
            ON rs_start.route_id = rs_end.route_id
            AND rs_start.seq_no < rs_end.seq_no
        JOIN 
            station ss ON rs_start.station_id = ss.station_id
        JOIN 
            station es ON rs_end.station_id = es.station_id
        JOIN 
            route r ON r.route_id = rs_start.route_id
        JOIN 
            train t ON t.route_id = r.route_id
        WHERE
            ss.station_name = %s
            AND es.station_name = %s
            AND LOCATE(
                CASE DAYOFWEEK(%s)
                    WHEN 1 THEN 'Su'
                    WHEN 2 THEN 'Mo'
                    WHEN 3 THEN 'Tu'
                    WHEN 4 THEN 'We'
                    WHEN 5 THEN 'Th'
                    WHEN 6 THEN 'Fr'
                    WHEN 7 THEN 'Sa'
                END,    
                t.runs_on
            ) > 0
        ORDER BY 
            rs_start.arr_time;
    """

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, (start_station, end_station, journey_date))
        trains = cursor.fetchall()
        if not trains:
            return jsonify(None)
        serialized_trains = [serialize_row(train) for train in trains]
        print(f"Found {len(serialized_trains)} trains.")
        return jsonify(serialized_trains)
    except Exception as e:
        print("Error in /api/searchTrains:", e)
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()


@app.route('/api/seats', methods=['POST'])
def avail_seats():
    data = request.get_json()
    journey_date = data.get('journey_date')
    train_id = int(data.get('train_id'))

    query = """
        SELECT
            s.seat_type,
            COUNT(s.seat_id) AS total_seats,
            COUNT(t.seat_id) AS booked_seats,
            COUNT(s.seat_id) - COUNT(t.seat_id) AS available_seats
        FROM seat s
        JOIN coach c ON c.coach_id = s.coach_id
        LEFT JOIN ticket t ON t.seat_id = s.seat_id AND t.journey_date = %s
        WHERE c.train_id = %s
        GROUP BY s.seat_type;
    """

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, (journey_date, train_id))
        seats = cursor.fetchall()
        if not seats:
            return jsonify([])
        print(f"Found {len(seats)} seats.")
        return jsonify(seats)
    except Exception as e:
        print("Error in /api/seats:", e)
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()


if __name__ == '__main__':
    app.run(debug=True)
