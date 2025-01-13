import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect('f1_race_analyzer.db')
cursor = conn.cursor()

# Define table schemas
table_schemas = {
    "Circuits": """
        CREATE TABLE IF NOT EXISTS Circuits (
            circuitId TEXT PRIMARY KEY,
            circuitRef TEXT,
            name TEXT,
            location TEXT,
            country TEXT,
            lat REAL,
            lng REAL,
            alt REAL,
            url TEXT
        );
    """,
    "Drivers": """
        CREATE TABLE IF NOT EXISTS Drivers (
            driverId TEXT PRIMARY KEY,
            forename TEXT,
            surname TEXT,
            dob TEXT,
            nationality TEXT,
            number INTEGER,
            code TEXT,
            url TEXT
        );
    """,
    "Races": """
        CREATE TABLE IF NOT EXISTS Races (
            raceId TEXT PRIMARY KEY,
            year INTEGER,
            round INTEGER,
            circuitId TEXT,
            name TEXT,
            date TEXT,
            time TEXT,
            url TEXT,
            fp1_date TEXT,
            fp1_time TEXT,
            fp2_date TEXT,
            fp2_time TEXT,
            fp3_date TEXT,
            fp3_time TEXT,
            quali_date TEXT,
            quali_time TEXT,
            sprint_date TEXT,
            sprint_time TEXT
        );
    """,
    "Results": """
        CREATE TABLE IF NOT EXISTS Results (
            resultId TEXT PRIMARY KEY,
            raceId TEXT,
            driverId TEXT,
            constructorId TEXT,
            number INTEGER,
            grid INTEGER,
            position INTEGER,
            positionText TEXT,
            positionOrder INTEGER,
            points REAL,
            laps INTEGER,
            time TEXT,
            milliseconds INTEGER,
            fastestLap INTEGER,
            rank INTEGER,
            fastestLapTime TEXT,
            fastestLapSpeed REAL,
            statusId TEXT
        );
    """,
    "DriverStandings": """
        CREATE TABLE IF NOT EXISTS DriverStandings (
            driverStandingsId TEXT PRIMARY KEY,
            driverId TEXT,
            points REAL,
            wins INTEGER,
            position INTEGER,
            positionText TEXT
        );
    """,
    "ConstructorStandings": """
        CREATE TABLE IF NOT EXISTS ConstructorStandings (
            constructorStandingsId TEXT PRIMARY KEY,
            constructorId TEXT,
            points REAL,
            wins INTEGER,
            position INTEGER,
            positionText TEXT
        );
    """,
    "LapTimes": """
        CREATE TABLE IF NOT EXISTS LapTimes (
            raceId TEXT,
            driverId TEXT,
            lap INTEGER,
            position INTEGER,
            time TEXT,
            milliseconds INTEGER
        );
    """,
    "PitStops": """
        CREATE TABLE IF NOT EXISTS PitStops (
            raceId TEXT,
            driverId TEXT,
            stop INTEGER,
            lap INTEGER,
            time TEXT,
            duration TEXT,
            milliseconds INTEGER
        );
    """,
    "Qualifying": """
        CREATE TABLE IF NOT EXISTS Qualifying (
            qualifyId TEXT PRIMARY KEY,
            raceId TEXT,
            driverId TEXT,
            constructorId TEXT,
            number INTEGER,
            position INTEGER,
            q1 TEXT,
            q2 TEXT,
            q3 TEXT
        );
    """,
    "Seasons": """
        CREATE TABLE IF NOT EXISTS Seasons (
            year INTEGER PRIMARY KEY,
            url TEXT
        );
    """,
    "Status": """
        CREATE TABLE IF NOT EXISTS Status (
            statusId TEXT PRIMARY KEY,
            status TEXT
        );
    """
}

for table_name, schema in table_schemas.items():
    print(f"Creating table: {table_name}")
    cursor.execute(schema)
    
conn.commit()

conn.close()
print("All tables created successfully!")
