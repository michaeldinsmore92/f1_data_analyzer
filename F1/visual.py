import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Connect to the SQLite database
conn = sqlite3.connect('f1_race_analyzer.db')

def fetch_data(query):
    return pd.read_sql_query(query, conn)

# Helper to check for empty data
def validate_and_plot(df, plot_func):
    if df.empty:
        print("No data available for the specified query.")
    else:
        print(df.head())
        plot_func(df)

# Visual 1: Driver Standings Over a Season (Bar Chart)
def plot_driver_standings(df):
    plt.figure(figsize=(10, 6))
    plt.barh(df['driver_name'], df['total_points'], color='skyblue')
    plt.title('Driver Standings (2023)', fontsize=16)
    plt.xlabel('Total Points', fontsize=12)
    plt.ylabel('Driver Name', fontsize=12)
    plt.gca().invert_yaxis() # Rank from top to bottom
    plt.tight_layout()
    plt.show()

query = """
SELECT Drivers.Name AS driver_name, SUM(Results.Points) AS total_points
FROM Results
JOIN Drivers ON Results.Driver_ID = Drivers.ID
JOIN Races ON Results.Race_ID = Races.ID
WHERE Races.Date BETWEEN '2023-01-01' AND '2023-12-31'
GROUP BY Drivers.Name
ORDER BY total_points DESC;
"""

df = fetch_data(query)
validate_and_plot(df, plot_driver_standings)

# Visual 2: Team Rankings (Bar Chart)
def plot_team_rankings(df):
    fig = px.bar(df, x='team_name', y='total_points', title='Team Rankings (2023)', text='total_points')
    fig.update_traces(textposition='outside')
    fig.update_layout(xaxis_title='Team', yaxis_title='Total Points', title_x=0.5)
    fig.show()

query = """
SELECT Teams.Name AS team_name, SUM(Results.Points) AS total_points
FROM Results
JOIN Teams ON Results.Team_ID = Teams.ID
JOIN Races ON Results.Race_ID = Races.ID
WHERE Races.Date BETWEEN '2023-01-01' AND '2023-12-31'
GROUP BY Teams.Name
ORDER BY total_points DESC;
"""
df = fetch_data(query)
validate_and_plot(df, plot_team_rankings)

# Visual 3: Driver Points Progression Over the Season (Line Chart)
def plot_points_progression(df):
    print("Data for points progression (unique):\n", df.head())
    pivot_df = df.pivot(index='race_name', columns='driver_name', values='total_points')
    if pivot_df.empty:
        print("No data available for the pivot table.")
    else:
        pivot_df.plot(kind='line', figsize=(12, 6), marker='o')
        plt.title('Driver Points Progression (2023)', fontsize=16)
        plt.xlabel('Race', fontsize=12)
        plt.ylabel('Points', fontsize=12)
        plt.legend(title='Driver', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=10)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

query = """
SELECT Races.Name AS race_name, SUM(Results.Points) AS total_points, Drivers.Name AS driver_name
FROM Results
JOIN Races ON Results.Race_ID = Races.ID
JOIN Drivers ON Results.Driver_ID = Drivers.ID
WHERE Races.Date BETWEEN '2023-01-01' AND '2023-12-31'
GROUP BY race_name, driver_name
ORDER BY Races.Date;
"""

df = fetch_data(query)
validate_and_plot(df, plot_points_progression)
