import requests
import sqlite3
import time

# Connect to SQLite database
conn = sqlite3.connect('f1_race_analyzer.db')
cursor = conn.cursor()

# Function to fetch and insert race results from the API
def fetch_and_insert_race_data(season, round_number):
    url = f"http://api.jolpi.ca/ergast/f1/{season}/{round_number}/results.json"
    while True:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            races = data['MRData']['RaceTable']['Races']
            if not races:
                print(f"No race data found for season {season}, round {round_number}. Skipping...")
                return False # No more races in this season
            
            race = races[0]
            race_name = race['raceName']
            race_date = race['date']
            circuit_name = race['Circuit']['circuitName']
            location = race['Circuit']['Location']
            circuit_location = f"{location['locality']}, {location['country']}"
            
            print(f"Processing race: {race_name} ({race_date})")
            
            # Insert Circuit into Circuits Table
            cursor.execute("""
                INSERT INTO Circuits (Name, Location, Country)
                VALUES (?, ?, ?)
            """, (circuit_name, location['locality'], location['country']))
            
            # Insert Race into Races Table
            cursor.execute("""
                INSERT INTO Races (Name, Date, Circuit_ID)
                VALUES (?, ?, (SELECT ID FROM Circuits WHERE Name = ?))
            """, (race_name, race_date, circuit_name))
            
            # Insert Results into Results Table
            for result in race['Results']:
                driver = result['Driver']
                constructor = result['Constructor']
                position = result['position']
                points = float(result.get('points', 0.0))
                fastest_lap = result.get('FastestLap', {}).get('rank', None)
                
                print(f"Driver: {driver['givenName']} {driver['familyName']}, Team: {constructor['name']}, Points: {points}")
                
                cursor.execute("""
                    INSERT OR IGNORE INTO Drivers (Name)
                    VALUES (?);
                """, (f"{driver['givenName']} {driver['familyName']}",))
                
                cursor.execute("""
                    INSERT OR IGNORE INTO Teams (Name)
                    VALUES (?);
                """, (constructor['name'],))
                
                cursor.execute("SELECT ID FROM Drivers WHERE Name = ?", (f"{driver['givenName']} {driver['familyName']}",))
                driver_id = cursor.fetchone()
                driver_id = driver_id[0] if driver_id else None
                    
                cursor.execute("SELECT ID FROM Teams WHERE Name = ?", (constructor['name'],))
                team_id = cursor.fetchone()
                team_id = team_id[0] if team_id else None
                    
                try:
                    if driver_id and team_id:
                        cursor.execute("""
                            INSERT OR IGNORE INTO Results (Race_ID, Driver_ID, Team_ID, Position, Points, Fastest_Lap)
                            VALUES (
                                (SELECT ID FROM Races WHERE Name = ?),
                                ?, ?, ?, ?, ?
                            );
                        """, (race_name, driver_id, team_id, position, points, fastest_lap))
                except sqlite3.IntegrityError as e:
                    print(f"IntegrityError: {e} - Race: {race_name}, Driver: {driver['givenName']} {driver['familyName']}")
                
            conn.commit()
            print(f"Race data for {race_name} ({season}, Round {round_number}) added successfully!")
            return True
        elif response.status_code == 429:
            retry_after = int(response.headers.get('Retry-After', 60))
            print(f"Rate limit hit. Retrying after {retry_after} seconds...")
            time.sleep(retry_after)
        else:
            print(f"Failed to fetch data for {season}, Round {round_number}: {response.status_code}")
            return False

# Loop through all seasons and rounds
def fetch_all_data(start_season, end_season):
    for season in range(start_season, end_season + 1):
        round_number = 1
        while True:
            success = fetch_and_insert_race_data(season, round_number)
            if not success:
                break # No more rounds in this season
            round_number += 1
            
# Fetch data for all seasons
fetch_all_data(2010, 2024)

# Close connection
conn.close()
print("All race data imported successfully!")
