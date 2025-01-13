import sqlite3
import pandas as pd

conn = sqlite3.connect('f1_race_analyzer.db')
cursor = conn.cursor()

csv_to_table = {
    'circuits.csv': 'Curcuits',
    'drivers.csv': 'Drivers',
    'races.csv': 'Races',
    'results.csv': 'Results',
    'driver_standings.csv': 'Standings',
    'constructor_standings.csv': 'Standings',
    'lap_times.csv': 'LapTimes',
    'pit_stops.csv': 'PitStops',
    'qualifying.csv': 'Qualifying',
    'seasons.csv': 'Seasons',
    'status.csv': 'Status'
}

def get_table_columns(table_name):
    cursor.execute(f"PRAGMA table_info({table_name});")
    return [col[1] for col in cursor.fetchall()]

def get_csv_columns(csv_file):
    df = pd.read_csv(csv_file)
    return df.columns.tolist()

def compare_columns(csv_file, table_name):
    csv_columns = get_csv_columns(csv_file)
    db_columns = get_table_columns(table_name)
    missing_in_db = [col for col in csv_columns if col not in db_columns]
    extra_in_db = [col for col in db_columns if col not in csv_columns]
    return missing_in_db, extra_in_db

for csv_file, table_name in csv_to_table.items():
    try:
        print(f"\nComparing columns for CSV: {csv_file} and Table: {table_name}")
        missing_in_db, extra_in_db = compare_columns(csv_file, table_name)
        if missing_in_db:
            print(f" Missing in DB: {missing_in_db}")
        if extra_in_db:
            print(f" Extra in DB: {extra_in_db}")
        if not missing_in_db and not extra_in_db:
            print(" All columns match!")
    except Exception as e:
        print(f"Error processing {csv_file} and {table_name}: {e}")
        
conn.close()
