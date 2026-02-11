import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234s',
    database ='intercity_db'
)

cursor =conn.cursor()

# Station
cursor.execute("""
CREATE TABLE IF NOT EXISTS station (
    station_id INT PRIMARY KEY,
    station_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    station_code VARCHAR(30)
)
""")

# Route
cursor.execute("""
CREATE TABLE IF NOT EXISTS route (
    route_id INT PRIMARY KEY,
    route_name VARCHAR(100) NOT NULL,
    start_station INT NOT NULL,
    end_station INT NOT NULL,
    total_distance INT NOT NULL,
    duration INT,
    FOREIGN KEY (start_station) REFERENCES station(station_id),
    FOREIGN KEY (end_station) REFERENCES station(station_id)
)
""")

# Train
cursor.execute("""
CREATE TABLE IF NOT EXISTS train (
    train_id INT PRIMARY KEY,
    train_name VARCHAR(100) NOT NULL,
    train_type VARCHAR(50),
    runs_on VARCHAR(200),
    route_id INT NOT NULL,
    FOREIGN KEY (route_id) REFERENCES route(route_id)
)
""")

# Coach
cursor.execute("""
CREATE TABLE IF NOT EXISTS coach (
    coach_id INT PRIMARY KEY,
    coach_code VARCHAR(100),
    coach_type VARCHAR(100),
    train_id INT,
    FOREIGN KEY (train_id) REFERENCES train(train_id)
)
""")

# Seat
cursor.execute("""
CREATE TABLE IF NOT EXISTS seat (
    seat_id INT PRIMARY KEY,
    coach_id INT NOT NULL,
    seat_number VARCHAR(200),
    seat_type VARCHAR(100),
    FOREIGN KEY (coach_id) REFERENCES coach(coach_id)
)
""")

# Passenger
cursor.execute("""
CREATE TABLE IF NOT EXISTS passenger (
    passenger_id INT PRIMARY KEY,
    pass_name VARCHAR(100) NOT NULL,
    pass_age INT NOT NULL,
    gender VARCHAR(50) NOT NULL
)
""")

# User
cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    user_id INT PRIMARY KEY,
    user_type VARCHAR(100),
    user_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    user_mobile_no VARCHAR(15)
)
""")

# Ticket
cursor.execute("""
CREATE TABLE IF NOT EXISTS ticket (
    ticket_id INT PRIMARY KEY,
    user_id INT,
    passenger_id INT NOT NULL,
    seat_id INT NOT NULL,
    booking_date DATE,
    journey_date DATE,
    start_station INT,
    end_station INT,
    distance INT,
    fare INT,
    FOREIGN KEY (user_id) REFERENCES user(user_id),
    FOREIGN KEY (passenger_id) REFERENCES passenger(passenger_id),
    FOREIGN KEY (seat_id) REFERENCES seat(seat_id),
    FOREIGN KEY (start_station) REFERENCES station(station_id),
    FOREIGN KEY (end_station) REFERENCES station(station_id)
)
""")

# Route_Station
cursor.execute("""
CREATE TABLE IF NOT EXISTS route_station (
    route_id INT NOT NULL,
    station_id INT NOT NULL,
    seq_no INT,
    arr_time TIME,
    dep_time TIME,
    dis_from_start INT,
    PRIMARY KEY (route_id, station_id),
    FOREIGN KEY (route_id) REFERENCES route(route_id),
    FOREIGN KEY (station_id) REFERENCES station(station_id)
)
""")

    