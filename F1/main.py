"""Build the F1 race database from the CSV files, then make the charts.

Run from the project folder:  python3 F1/main.py
"""
from csv2db import import_all
from sql import DB_PATH, create_tables
from visual import make_charts


def main():
    if DB_PATH.exists():
        DB_PATH.unlink()  # start fresh each run
    create_tables()
    import_all()
    make_charts()


if __name__ == "__main__":
    main()
