# F1 Data Analyzer

Turns 75 seasons of Formula 1 race data (1950–2024) into a SQLite database you can ask questions of, then draws charts from it. One command builds everything in about 5 seconds.

![Driver standings, 2024](images/driver_standings_2024.png)

**New to Python?** Start with the [user guide](docs/USER_GUIDE.md). It walks you through everything on a Mac, step by step, no coding experience needed. There's a [PDF version](docs/F1_Data_Analyzer_User_Guide.pdf) too.

## What this does

1. **Builds a database.** Creates 12 SQLite tables: drivers, teams, circuits, races, results, standings, lap times, pit stops, qualifying, seasons, and finishing status.
2. **Loads the data.** Reads 12 CSV files, about 688,000 rows in all, into those tables.
3. **Keeps the data clean.** Treats the files' `\N` markers as empty values, keeps only the columns each table expects, and skips rows already loaded, so it is safe to run again.
4. **Draws 4 charts** for the newest season in the data and saves them as PNG images.

## The charts

| Chart | What it shows |
|---|---|
| ![Driver standings](images/driver_standings_2024.png) | Final driver championship, top 10 (2024) |
| ![Constructor standings](images/team_standings_2024.png) | Final constructor (team) championship (2024) |
| ![Points progression](images/points_progression_2024.png) | How the top 5 drivers' points built up, round by round (2024) |
| ![Williams by season](images/williams_by_season.png) | Williams's championship points for every season since 2000 |

The 2024 numbers match the official final standings: Max Verstappen 437 points, and McLaren 666 points for the constructors' title.

## Quick start

You need Python 3.10 or newer.

```bash
git clone https://github.com/michaeldinsmore92/f1_data_analyzer.git
cd f1_data_analyzer && python3 -m pip install -r requirements.txt
python3 F1/main.py
```

The database is saved as `F1/f1_race_analyzer.db`, and the charts are saved in `images/`.

## What's inside

| File | What it does |
|---|---|
| `F1/main.py` | Runs everything in order: tables, data, charts |
| `F1/sql.py` | Defines the 12 tables and their keys |
| `F1/csv2db.py` | Loads each CSV file into its table |
| `F1/visual.py` | Queries the database and saves the charts |
| `F1/team_chart.py` | Draws any team's points by season: `python3 F1/team_chart.py "McLaren"` |
| `F1/compare_columns.py` | Checks that every CSV's columns match its table |
| `F1/api_data.py` | An early experiment that pulls race results from the Jolpica F1 API. It uses an older table layout and is not part of the main pipeline. |
| `F1/*.csv` | The race data |
| `images/` | The saved charts |
| `docs/` | The user guide, in Markdown and PDF |

## Ask the database your own questions

Open the database in any SQLite tool, or in Python:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("F1/f1_race_analyzer.db")
query = """
SELECT Races.year, Constructors.name AS team, ConstructorStandings.points
FROM ConstructorStandings
JOIN Races ON ConstructorStandings.raceId = Races.raceId
JOIN Constructors ON ConstructorStandings.constructorId = Constructors.constructorId
WHERE Constructors.name = 'Williams'
  AND Races.round = (SELECT MAX(round) FROM Races r2 WHERE r2.year = Races.year)
ORDER BY ConstructorStandings.points DESC
LIMIT 3;
"""
print(pd.read_sql_query(query, conn))
```

This prints Williams's three highest-scoring seasons: 2014 (320 points), 2015 (257), and 1996 (175). Because the points system changed, raw points favor recent seasons (see Notes).

To chart a different team, name it (and, if you like, the first season to show):

```bash
python3 F1/team_chart.py "McLaren"
python3 F1/team_chart.py "Red Bull" 2005
```

## Notes

- **Points systems changed over the years** (most recently in 2010, when a win went from 10 points to 25). Compare points across eras with care.
- **Data source:** the Ergast Motor Racing Database's CSV export. The original Ergast API has been retired; the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1) continues it.

## Author

Michael Dinsmore · [github.com/michaeldinsmore92](https://github.com/michaeldinsmore92)
