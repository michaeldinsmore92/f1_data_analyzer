import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect('f1_race_analyzer.db')
cursor = conn.cursor()

# Define a function to load CSV data into a database table
def load_csv_to_table(csv_file, table_name, column_mapping=None):
    print(f"Importing {csv_file} into {table_name}...")
    try:
        # Load CSV into a Pandas DataFrame
        df = pd.read_csv(csv_file)
        
        # Rename columns if a mapping is provided
        if column_mapping:
            df.rename(columns=column_mapping, inplace=True)
        
        # Insert DataFrame into SQLite table
        if table_name in ['Teams', 'Circuits', 'Drivers', 'Standings']:
            for _, row in df.iterrows():
                query = f"""
                    INSERT OR IGNORE INTO {table_name} ({', '.join(row.index)})
                    VALUES ({', '.join(['?' for _ in row])});
                """
                cursor.execute(query, tuple(row))
            conn.commit()
            print(f"Successfully imported {csv_file} into {table_name}!")
        else:
            df.to_sql(table_name, conn, if_exists='append', index=False)
            print(f"Successfully imported {csv_file} into {table_name}!")
    except Exception as e:
        print(f"Error importing {csv_file} into {table_name}: {e}")
        
# List of CSV files and their corresponding database tables
csv_to_table = {
    'circuits.csv': ('Circuits', {
        'circuitId': 'circuitId', 'circuitRef': 'circuitRef', 'name': 'name',
        'location': 'location', 'country': 'country', 'lat': 'lat', 'lng': 'lng',
        'alt': 'alt', 'url': 'url'
    }),
    'drivers.csv': ('Drivers', {
        'driverId': 'driverId', 'forename': 'forename', 'surname': 'surname',
        'dob': 'dob', 'nationality': 'nationality', 'number': 'number',
        'code': 'code', 'url': 'url'
    }),
    'races.csv': ('Races', {
        'raceId': 'raceId', 'round': 'round', 'year': 'year',
        'circuitId': 'circuitId', 'name': 'name', 'date': 'date',
        'fp1_date': 'fp1_date', 'fp1_time': 'fp1_time', 'fp2_date': 'fp2_date',
        'fp2_time': 'fp2_time', 'fp3_date': 'fp3_date', 'fp3_time': 'fp3_time',
        'quali_date': 'quali_date', 'quali_time': 'quali_time', 'sprint_date': 'sprint_date',
        'sprint_time': 'sprint_time', 'time': 'time', 'url': 'url'
    }),
    'results.csv': ('Results', {
        'resultId': 'resultId', 'raceId': 'raceId', 'driverId': 'driverId',
        'constructorId': 'constructorId', 'number': 'number', 'grid': 'grid',
        'position': 'position', 'positionText': 'positionText', 'positionOrder': 'positionOrder',
        'laps': 'laps', 'time': 'time', 'milliseconds': 'milliseconds',
        'fastestLap': 'fastestLap', 'fastestLapTime': 'fastestLapTime', 'fastestLapSpeed': 'fastestLapSpeed',
        'statusId': 'statusId'
    }),
    'driver_standings.csv': ('Standings', {
        'driverStandingsId': 'driverStandingsId', 'driverId': 'driverId',
        'points': 'points', 'wins': 'wins', 'position': 'position',
        'positionText': 'positionText'
    }),
    'constructor_standings.csv': ('Standings', {
        'constructorStandingsId': 'constructorStandingsId', 'constructorId': 'constructorId',
        'points': 'points', 'wins': 'wins', 'position': 'position',
        'positionText': 'positionText'
    }),
    'lap_times.csv': ('LapTimes', None),
    'pit_stops.csv': ('PitStops', None),
    'qualifying.csv': ('Qualifying', None),
    'seasons.csv': ('Seasons', None),
    'status.csv': ('Status', None)
}

# Import each CSV into its corresponding table
for csv_file, (table_name, column_mapping) in csv_to_table.items():
    load_csv_to_table(csv_file, table_name, column_mapping)
    
# Close the connection
conn.close()
print('All CSV data imported successfully!')
