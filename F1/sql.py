"""Create the empty tables for the F1 race database."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("f1_race_analyzer.db")

# Define table schemas
table_schemas = {
    "Circuits": """
        CREATE TABLE IF NOT EXISTS Circuits (
            circuitId INTEGER PRIMARY KEY,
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
            driverId INTEGER PRIMARY KEY,
            forename TEXT,
            surname TEXT,
            dob TEXT,
            nationality TEXT,
            number INTEGER,
            code TEXT,
            url TEXT
        );
    """,
    "Constructors": """
        CREATE TABLE IF NOT EXISTS Constructors (
            constructorId INTEGER PRIMARY KEY,
            constructorRef TEXT,
            name TEXT,
            nationality TEXT,
            url TEXT
        );
    """,
    "Races": """
        CREATE TABLE IF NOT EXISTS Races (
            raceId INTEGER PRIMARY KEY,
            year INTEGER,
            round INTEGER,
            circuitId INTEGER,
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
            resultId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            constructorId INTEGER,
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
            statusId INTEGER
        );
    """,
    "DriverStandings": """
        CREATE TABLE IF NOT EXISTS DriverStandings (
            driverStandingsId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            points REAL,
            wins INTEGER,
            position INTEGER,
            positionText TEXT
        );
    """,
    "ConstructorStandings": """
        CREATE TABLE IF NOT EXISTS ConstructorStandings (
            constructorStandingsId INTEGER PRIMARY KEY,
            raceId INTEGER,
            constructorId INTEGER,
            points REAL,
            wins INTEGER,
            position INTEGER,
            positionText TEXT
        );
    """,
    "LapTimes": """
        CREATE TABLE IF NOT EXISTS LapTimes (
            raceId INTEGER,
            driverId INTEGER,
            lap INTEGER,
            position INTEGER,
            time TEXT,
            milliseconds INTEGER,
            PRIMARY KEY (raceId, driverId, lap)
        );
    """,
    "PitStops": """
        CREATE TABLE IF NOT EXISTS PitStops (
            raceId INTEGER,
            driverId INTEGER,
            stop INTEGER,
            lap INTEGER,
            time TEXT,
            duration TEXT,
            milliseconds INTEGER,
            PRIMARY KEY (raceId, driverId, stop)
        );
    """,
    "Qualifying": """
        CREATE TABLE IF NOT EXISTS Qualifying (
            qualifyId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            constructorId INTEGER,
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
            statusId INTEGER PRIMARY KEY,
            status TEXT
        );
    """
}


def create_tables(db_path=DB_PATH):
    """Create every table in table_schemas (safe to run more than once)."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    for table_name, schema in table_schemas.items():
        print(f"Creating table: {table_name}")
        cursor.execute(schema)
    conn.commit()
    conn.close()
    print("All tables created successfully!")


if __name__ == "__main__":
    create_tables()
