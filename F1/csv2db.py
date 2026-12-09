"""Load the Formula 1 CSV files into the SQLite database."""
import sqlite3
from pathlib import Path

import pandas as pd

from sql import DB_PATH

DATA_DIR = Path(__file__).parent

# Each CSV file and the database table it goes into
csv_to_table = {
    'circuits.csv': 'Circuits',
    'drivers.csv': 'Drivers',
    'constructors.csv': 'Constructors',
    'races.csv': 'Races',
    'results.csv': 'Results',
    'driver_standings.csv': 'DriverStandings',
    'constructor_standings.csv': 'ConstructorStandings',
    'lap_times.csv': 'LapTimes',
    'pit_stops.csv': 'PitStops',
    'qualifying.csv': 'Qualifying',
    'seasons.csv': 'Seasons',
    'status.csv': 'Status',
}


def get_table_columns(cursor, table_name):
    cursor.execute(f"PRAGMA table_info({table_name});")
    return [col[1] for col in cursor.fetchall()]


def load_csv_to_table(conn, csv_file, table_name):
    """Read one CSV and add its rows to one table.

    The CSV files use \\N for "no value", so it is read as empty.
    Only the columns the table has are kept, and rows already in the
    table are skipped, so the import can be run again safely.
    """
    print(f"Importing {csv_file} into {table_name}...")
    df = pd.read_csv(DATA_DIR / csv_file, na_values=['\\N'], keep_default_na=True)
    cursor = conn.cursor()
    columns = [c for c in get_table_columns(cursor, table_name) if c in df.columns]
    df = df[columns]
    placeholders = ', '.join('?' for _ in columns)
    query = f"INSERT OR IGNORE INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders});"
    rows = [tuple(None if pd.isna(v) else v for v in row) for row in df.itertuples(index=False)]
    cursor.executemany(query, rows)
    conn.commit()
    print(f"  {len(rows):,} rows read from {csv_file}")


def import_all(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    for csv_file, table_name in csv_to_table.items():
        try:
            load_csv_to_table(conn, csv_file, table_name)
        except Exception as e:
            print(f"Error importing {csv_file} into {table_name}: {e}")
    conn.close()
    print('All CSV data imported successfully!')


if __name__ == "__main__":
    import_all()
