import mysql.connector
from datetime import date, timedelta    
import random 

conn = mysql.connector.connect(
    host = 'localhost',
    user ='root',
    password ='1234s',
    database ='intercity_db'
)

cursor = conn.cursor()

#stations
stations = [
    (1, 'Howrah Junction', 'Kolkata', 'HWH'),
    (2, 'Chhatrapati Shivaji Maharaj Terminus', 'Mumbai', 'CSMT'),
    (3, 'New Delhi', 'Delhi', 'NDLS'),
    (4, 'Chennai Central', 'Chennai', 'MAS'),
    (5, 'Secunderabad Junction', 'Hyderabad', 'SC'),
    (6, 'Ahmedabad Junction', 'Ahmedabad', 'ADI'),
    (7, 'Bengaluru City Junction', 'Bengaluru', 'SBC'),
    (8, 'Patna Junction', 'Patna', 'PNBE'),
    (9, 'Pune Junction', 'Pune', 'PUNE'),
    (10, 'Nagpur Junction', 'Nagpur', 'NGP')
]
cursor.executemany("INSERT INTO station VALUES (%s, %s, %s, %s)", stations)

# ROUTE
routes = [
    (1, 'East-West Express', 1, 2, 2000, 24),
    (2, 'North-South Express', 3, 4, 2100, 25),
    (3, 'Deccan Special', 9, 5, 600, 9),
    (4, 'Central Connect', 6, 10, 850, 10),
    (5, 'Peninsula Link', 7, 4, 360, 6),
    (6, 'Capital Express', 3, 8, 1050, 13),
    (7, 'Ganga Express', 8, 1, 650, 11),
    (8, 'Western Explorer', 6, 2, 900, 10),
    (9, 'Southern Trail', 4, 5, 700, 12),
    (10, 'Metro Loop', 9, 7, 450, 7)
]
cursor.executemany("INSERT INTO route VALUES (%s, %s, %s, %s, %s, %s)", routes)

# TRAIN
trains = [
    (1, 'Kolkata-Mumbai SF', 'Superfast', 'M,Tu,Th,Sa', 1),
    (2, 'Delhi-Chennai Exp', 'Express', 'W,F,Su', 2),
    (3, 'Pune-Hyderabad Int', 'Intercity', 'M Tu W Th F Sa Su', 3),
    (4, 'Ahmedabad-Nagpur Exp', 'Express', 'M,Th', 4),
    (5, 'Bengaluru-Chennai SF', 'Superfast', 'Tu,F,S', 5),
    (6, 'Delhi-Patna Mail', 'Mail', 'M Tu W Th F Sa Su', 6),
    (7, 'Patna-Kolkata Link', 'Express', 'M Tu W Th F Sa Su', 7),
    (8, 'Ahmedabad-Mumbai SF', 'Superfast', 'W,Sa', 8),
    (9, 'Chennai-Hyderabad SF', 'Superfast', 'M,F', 9),
    (10, 'Pune-Bengaluru SF', 'Superfast', 'Tu,Th,Sa', 10)
]
cursor.executemany("INSERT INTO train VALUES (%s, %s, %s, %s, %s)", trains)


#Coaches
coaches = [
    (1, 'S1', 'SL', 1),
    (2, 'S2', 'SL', 1),
    (3, 'S3', 'SL', 2),
    (4, 'S4', 'SL', 2),
    (5, 'S5', 'SL', 3),
    (6, 'A1', '1A', 1),
    (7, 'A2', '1A', 2),
    (8, 'A3', '1A', 3),
    (9, 'A4', '1A', 4),
    (10, 'A5', '1A', 5),
    (11, 'B1', '2A', 1),
    (12, 'B2', '2A', 2),
    (13, 'B3', '2A', 3),
    (14, 'B4', '2A', 4),
    (15, 'B5', '2A', 5),
    (16, 'C1', '3A', 1),
    (17, 'C2', '3A', 2),
    (18, 'C3', '3A', 3),
    (19, 'C4', '3A', 4),
    (20, 'C5', '3A', 5)
]

cursor.executemany("INSERT INTO coach VALUES (%s, %s, %s, %s)", coaches)


#seats
seats = []
seat_id = 1

for coach in coaches:
    coach_id = coach[0]
    coach_code = coach[1]
    seat_type = coach[2]
    for i in range(1, 11):  # 10 seats per coach
        seat_number = f'{coach_code}-{i}'
        seats.append((seat_id, coach_id, seat_number, seat_type))
        seat_id += 1

cursor.executemany("INSERT INTO seat VALUES (%s, %s, %s, %s)", seats)


#passenger
passengers = [
    (1, 'Aarav Sharma', 28, 'Male'),
    (2, 'Anaya Singh', 25, 'Female'),
    (3, 'Vivaan Patel', 35, 'Male'),
    (4, 'Diya Mehta', 22, 'Female'),
    (5, 'Krishna Rao', 40, 'Male'),
    (6, 'Meera Nair', 30, 'Female'),
    (7, 'Ishaan Roy', 27, 'Male'),
    (8, 'Saanvi Gupta', 33, 'Female'),
    (9, 'Rohan Verma', 19, 'Male'),
    (10, 'Kavya Joshi', 26, 'Female')
]
cursor.executemany("INSERT INTO passenger VALUES (%s, %s, %s, %s)", passengers)


#user
users = [
    (1, 'agent', 'Snehal_Agent', 'snehal.agent@example.com', '9876543210'),
    (2, 'normal', 'Rahul123', 'rahul123@example.com', '8123456780'),
    (3, 'agent', 'BookingMaster', 'bm@example.com', '9012345678'),
    (4, 'normal', 'Simran_89', 'simran89@example.com', '9988776655'),
    (5, 'normal', 'Raj_007', 'raj007@example.com', '9090909090'),
    (6, 'agent', 'QuickBooker', 'qb@example.com', '9345678901'),
    (7, 'normal', 'NehaS', 'neha@example.com', '8123456790'),
    (8, 'normal', 'AmitS', 'amit@example.com', '8123456700'),
    (9, 'agent', 'RailAgentX', 'rax@example.com', '9112233445'),
    (10, 'normal', 'KiranK', 'kiran@example.com', '8123456789')
]
cursor.executemany("INSERT INTO user VALUES (%s, %s, %s, %s, %s)", users)


#ticket
tickets = [
    (1, 1, 1, 1, date.today(), date.today() + timedelta(days=2), 1, 2, 2000, 1500),
    (2, 2, 2, 2, date.today(), date.today() + timedelta(days=3), 3, 4, 2100, 1600),
    (3, 3, 3, 3, date.today(), date.today() + timedelta(days=4), 9, 5, 600, 450),
    (4, 4, 4, 4, date.today(), date.today() + timedelta(days=2), 6, 10, 850, 700),
    (5, 5, 5, 5, date.today(), date.today() + timedelta(days=1), 7, 4, 360, 300),
    (6, 6, 6, 6, date.today(), date.today() + timedelta(days=5), 3, 8, 1050, 880),
    (7, 7, 7, 7, date.today(), date.today() + timedelta(days=6), 8, 1, 650, 520),
    (8, 8, 8, 8, date.today(), date.today() + timedelta(days=4), 6, 2, 900, 750),
    (9, 9, 9, 9, date.today(), date.today() + timedelta(days=3), 4, 5, 700, 600),
    (10, 10, 10, 10, date.today(), date.today() + timedelta(days=2), 9, 7, 450, 400)
]
cursor.executemany("""
    INSERT INTO ticket (
        ticket_id, user_id, passenger_id, seat_id, booking_date, journey_date,
        start_station, end_station, distance, fare
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
""", tickets)


#route-station 
route_stations = [
    
    (1, 1, 1, None, '06:00:00', 0),      
    (1, 8, 2, '09:00:00', '09:10:00', 650),  
    (1, 6, 3, '13:00:00', '13:10:00', 1300), 
    (1, 2, 4, '18:00:00', None, 2000),   

   
    (2, 3, 1, None, '07:00:00', 0),      
    (2, 8, 2, '10:30:00', '10:45:00', 650), 
    (2, 7, 3, '15:00:00', '15:10:00', 1700), 
    (2, 4, 4, '21:00:00', None, 2100),  

 
    (3, 9, 1, None, '06:00:00', 0),     
    (3, 10, 2, '07:30:00', '07:40:00', 300), 
    (3, 5, 3, '09:00:00', None, 600),   

    (4, 6, 1, None, '05:00:00', 0),     
    (4, 9, 2, '08:30:00', '08:40:00', 400), 
    (4, 10, 3, '11:30:00', None, 850),  

  
    (5, 7, 1, None, '06:30:00', 0),      
    (5, 5, 2, '07:45:00', '07:55:00', 180), 
    (5, 4, 3, '09:30:00', None, 360),

    (6, 3, 1, None, '07:45:00', 0),      
    (6, 1, 2, '11:30:00', '11:40:00', 500),
    (6, 8, 3, '14:15:00', None, 1050),   

    (7, 8, 1, None, '08:00:00', 0),      
    (7, 1, 2, '12:30:00', None, 650),    


    (8, 6, 1, None, '06:15:00', 0),     
    (8, 9, 2, '08:00:00', '08:10:00', 400),
    (8, 2, 3, '10:30:00', None, 900),   


    (9, 4, 1, None, '05:45:00', 0),     
    (9, 7, 2, '08:15:00', '08:25:00', 400),
    (9, 5, 3, '10:30:00', None, 700),   

  
    (10, 9, 1, None, '07:00:00', 0),    
    (10, 10, 2, '08:10:00', '08:20:00', 200), 
    (10, 7, 3, '09:30:00', None, 450)   
]

cursor.executemany("INSERT INTO route_station VALUES (%s, %s, %s, %s, %s, %s)", route_stations)
conn.commit()
