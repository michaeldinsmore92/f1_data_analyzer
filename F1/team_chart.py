"""Draw any team's championship points, season by season.

Run it from the project folder, after you've run F1/main.py once:

    python3 F1/team_chart.py "McLaren"
    python3 F1/team_chart.py "Red Bull" 2005

Put the team name in quotes. The number is the first season to show (2000 if you leave it out).
"""
import difflib
import sqlite3
import sys

from sql import DB_PATH
from visual import plot_team_history


def find_team(conn, typed_name):
    """Return the team's name exactly as the data spells it, or None."""
    row = conn.execute(
        "SELECT name FROM Constructors WHERE LOWER(name) = LOWER(?) LIMIT 1;",
        (typed_name,),
    ).fetchone()
    return row[0] if row else None


def close_matches(conn, typed_name):
    """Team names that look like what was typed, to help with spelling."""
    names = [r[0] for r in conn.execute("SELECT name FROM Constructors;").fetchall()]
    squash = {n.lower().replace(" ", ""): n for n in names}
    typed = typed_name.lower().replace(" ", "")
    contains = [n for key, n in squash.items() if typed in key]
    similar = [squash[k] for k in difflib.get_close_matches(typed, squash.keys(), n=5, cutoff=0.6)]
    return list(dict.fromkeys(similar + contains))[:6]


def seasons_since(conn, team, first_year):
    """How many seasons the team has final standings for, from first_year on."""
    row = conn.execute(
        """
        SELECT COUNT(*)
        FROM ConstructorStandings
        JOIN Races ON ConstructorStandings.raceId = Races.raceId
        JOIN Constructors ON ConstructorStandings.constructorId = Constructors.constructorId
        WHERE Constructors.name = ?
          AND Races.year >= ?
          AND Races.round = (SELECT MAX(r2.round) FROM Races r2 WHERE r2.year = Races.year);
        """,
        (team, first_year),
    ).fetchone()
    return row[0]


def main():
    if not DB_PATH.exists():
        print("I can't find the database yet. Run this first:  python3 F1/main.py")
        return

    typed_name = sys.argv[1] if len(sys.argv) > 1 else "Williams"
    first_year = 2000
    if len(sys.argv) > 2:
        if not sys.argv[2].isdigit():
            print(f'"{sys.argv[2]}" isn\'t a year. Try something like 1990.')
            return
        first_year = int(sys.argv[2])

    conn = sqlite3.connect(DB_PATH)
    team = find_team(conn, typed_name)
    if team is None:
        matches = close_matches(conn, typed_name)
        print(f'I couldn\'t find a team called "{typed_name}".')
        if matches:
            print("Did you mean one of these?  " + ", ".join(matches))
        conn.close()
        return

    if seasons_since(conn, team, first_year) == 0:
        print(f"{team} has no results from {first_year} on. Try an earlier year.")
        conn.close()
        return

    df = plot_team_history(conn, team, first_year)
    conn.close()
    print(f"{team}: {len(df)} seasons, from {df['year'].min()} to {df['year'].max()}.")


if __name__ == "__main__":
    main()
