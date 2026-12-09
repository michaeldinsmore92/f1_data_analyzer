"""Check that every CSV file's columns match its database table.

Prints any column that is in the CSV but not the table, or the other way around.
Run it after main.py has built the database.
"""
import sqlite3

import pandas as pd

from csv2db import DATA_DIR, csv_to_table, get_table_columns
from sql import DB_PATH


def compare_columns(cursor, csv_file, table_name):
    csv_columns = pd.read_csv(DATA_DIR / csv_file, nrows=0).columns.tolist()
    db_columns = get_table_columns(cursor, table_name)
    missing_in_db = [col for col in csv_columns if col not in db_columns]
    extra_in_db = [col for col in db_columns if col not in csv_columns]
    return missing_in_db, extra_in_db


def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for csv_file, table_name in csv_to_table.items():
        print(f"\n{csv_file} -> {table_name}")
        missing_in_db, extra_in_db = compare_columns(cursor, csv_file, table_name)
        if missing_in_db:
            print(f"  In the CSV but not loaded: {missing_in_db}")
        if extra_in_db:
            print(f"  In the table but not the CSV: {extra_in_db}")
        if not missing_in_db and not extra_in_db:
            print("  All columns match!")
    conn.close()


if __name__ == "__main__":
    main()
