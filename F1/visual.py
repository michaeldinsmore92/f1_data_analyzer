"""Make charts from the F1 race database and save them as PNG images."""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save image files; no window needed
import matplotlib.pyplot as plt
import pandas as pd

from sql import DB_PATH

IMAGES_DIR = Path(__file__).resolve().parent.parent / "images"
SKY_BLUE = "#29ABE2"
NAVY = "#1D2F4F"


def fetch_data(conn, query, params=()):
    return pd.read_sql_query(query, conn, params=params)


def latest_season(conn):
    """The newest season that has final standings in the data."""
    query = """
        SELECT MAX(Races.year) AS year
        FROM DriverStandings
        JOIN Races ON DriverStandings.raceId = Races.raceId;
    """
    return int(fetch_data(conn, query)["year"][0])


def final_round(conn, year):
    """The raceId of the last race of a season."""
    query = "SELECT raceId FROM Races WHERE year = ? ORDER BY round DESC LIMIT 1;"
    return int(fetch_data(conn, query, (year,))["raceId"][0])


def save(fig, name):
    IMAGES_DIR.mkdir(exist_ok=True)
    path = IMAGES_DIR / name
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path.name}")


# Chart 1: Driver championship standings (top 10)
def plot_driver_standings(conn, year):
    query = """
        SELECT Drivers.forename || ' ' || Drivers.surname AS driver_name,
               DriverStandings.points AS points
        FROM DriverStandings
        JOIN Drivers ON DriverStandings.driverId = Drivers.driverId
        WHERE DriverStandings.raceId = ?
        ORDER BY DriverStandings.position
        LIMIT 10;
    """
    df = fetch_data(conn, query, (final_round(conn, year),))
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(df["driver_name"], df["points"], color=SKY_BLUE)
    ax.bar_label(bars, fmt="%g", padding=3, color=NAVY)
    ax.invert_yaxis()  # leader at the top
    ax.set_title(f"Driver Standings, {year} (Top 10)", fontsize=16, color=NAVY)
    ax.set_xlabel("Championship points")
    save(fig, f"driver_standings_{year}.png")
    return df


# Chart 2: Constructor (team) championship standings
def plot_team_standings(conn, year):
    query = """
        SELECT Constructors.name AS team_name,
               ConstructorStandings.points AS points
        FROM ConstructorStandings
        JOIN Constructors ON ConstructorStandings.constructorId = Constructors.constructorId
        WHERE ConstructorStandings.raceId = ?
        ORDER BY ConstructorStandings.position;
    """
    df = fetch_data(conn, query, (final_round(conn, year),))
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(df["team_name"], df["points"], color=SKY_BLUE)
    ax.bar_label(bars, fmt="%g", padding=3, color=NAVY)
    ax.set_title(f"Constructor Standings, {year}", fontsize=16, color=NAVY)
    ax.set_ylabel("Championship points")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    save(fig, f"team_standings_{year}.png")
    return df


# Chart 3: Points progression through the season (top 5 drivers)
def plot_points_progression(conn, year):
    query = """
        SELECT Races.round AS round,
               Drivers.forename || ' ' || Drivers.surname AS driver_name,
               DriverStandings.points AS points
        FROM DriverStandings
        JOIN Races ON DriverStandings.raceId = Races.raceId
        JOIN Drivers ON DriverStandings.driverId = Drivers.driverId
        WHERE Races.year = ?
          AND DriverStandings.driverId IN (
              SELECT driverId FROM DriverStandings
              WHERE raceId = ? ORDER BY position LIMIT 5)
        ORDER BY Races.round;
    """
    df = fetch_data(conn, query, (year, final_round(conn, year)))
    pivot_df = df.pivot(index="round", columns="driver_name", values="points")
    order = pivot_df.iloc[-1].sort_values(ascending=False).index
    fig, ax = plt.subplots(figsize=(12, 6))
    pivot_df[order].plot(ax=ax, marker="o", linewidth=2)
    ax.set_title(f"Points Progression, {year} (Top 5 Drivers)", fontsize=16, color=NAVY)
    ax.set_xlabel("Round")
    ax.set_ylabel("Championship points")
    ax.legend(title="Driver", bbox_to_anchor=(1.02, 1), loc="upper left")
    save(fig, f"points_progression_{year}.png")
    return pivot_df


# Chart 4: One team's championship points by season
def plot_team_history(conn, team_name="Williams", first_year=2000):
    query = """
        SELECT Races.year AS year, ConstructorStandings.points AS points
        FROM ConstructorStandings
        JOIN Races ON ConstructorStandings.raceId = Races.raceId
        JOIN Constructors ON ConstructorStandings.constructorId = Constructors.constructorId
        WHERE Constructors.name = ?
          AND Races.year >= ?
          AND Races.round = (SELECT MAX(r2.round) FROM Races r2 WHERE r2.year = Races.year)
        ORDER BY Races.year;
    """
    df = fetch_data(conn, query, (team_name, first_year))
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["year"], df["points"], marker="o", color=SKY_BLUE, linewidth=2)
    ax.set_title(f"{team_name}: Championship Points by Season", fontsize=16, color=NAVY)
    ax.set_xlabel("Season")
    ax.set_ylabel("Points")
    ax.grid(alpha=0.3)
    save(fig, f"{team_name.lower().replace(' ', '_')}_by_season.png")
    return df


def make_charts(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    year = latest_season(conn)
    print(f"Latest season in the data: {year}")
    plot_driver_standings(conn, year)
    plot_team_standings(conn, year)
    plot_points_progression(conn, year)
    plot_team_history(conn, "Williams")
    conn.close()


if __name__ == "__main__":
    make_charts()
