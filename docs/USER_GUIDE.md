# Explore 75 Years of Formula 1 on Your Own Mac

A user guide for the F1 Data Analyzer · Michael Dinsmore · December 2026

I love Formula 1, and I'm a Williams fan through and through. I built the F1 Data Analyzer so I could answer my own questions about the sport's history: who won the most, which tracks have hosted the most races, and how my team has done, season by season.

This guide walks you through it from scratch. You don't need to know how to code. If you can copy and paste, you can do this.

**How long it takes:** about 20 minutes.

**What you'll get:** every Formula 1 season from 1950 through 2024 in a database on your own Mac, four charts of the 2024 season and Williams's history, a chart of any team you choose, and a way to ask the data your own questions.

This guide is written for Macs. The project also works on Windows and Linux, but the steps and commands here are the Mac ones.

## Before you start

| You'll need | Why it matters |
|---|---|
| A Mac | Every step and command here is written for macOS. |
| Python 3.10 or newer | Python is the language the project is written in. Step 1 shows you how to get it. |
| A few hundred megabytes of free space | For the race data, the database, and the tools the project uses. |
| Internet, but only for setup | You need it to download Python, the project, and its tools. After that, everything runs offline. |

## A few words you'll see

You don't need to memorize these. Just come back here if a word trips you up.

| Word | What it means |
|---|---|
| **Terminal** | An app on your Mac where you type commands instead of clicking. You'll find it in Applications, inside the Utilities folder. |
| **Command** | One line you type into Terminal. You run it by pressing Return. |
| **Python** | The programming language the project is written in. You don't need to read it; your Mac just needs it installed. |
| **Database** | One file that holds all the race data, organized into tables, so you can ask it questions. |
| **SQL** | The language you use to ask a database questions. I'll give you ready-to-paste questions in Step 8. |

## Step 1: Install Python

1. Go to **python.org/downloads**.
2. Click the button to download the latest version for macOS.
3. Open the downloaded file and follow the installer.
4. Open **Terminal**. The quickest way is to press Command + Space, type *Terminal*, and press Return.
5. Type `python3 --version` and press Return.

> You're done when Terminal answers with Python 3.10 or newer, like Python 3.13.1.

## Step 2: Download the project

1. Go to **github.com/michaeldinsmore92/f1_data_analyzer**.
2. Click the green **Code** button, then click **Download ZIP**.
3. Open your **Downloads** folder in Finder. If the ZIP file is still zipped, double-click it.

> You're done when you have a folder called **f1_data_analyzer-main**.

## Step 3: Point Terminal at the project

Terminal needs to know which folder you're working in.

1. In Terminal, type `cd` and a space. Don't press Return yet.
2. Drag the **f1_data_analyzer-main** folder from Finder into the Terminal window. Its location appears after `cd`.
3. Press Return.
4. Type `ls` and press Return.

> You're done when the list includes **F1**, **README.md**, and **requirements.txt**.

## Step 4: Install the tools the project uses

The project leans on a few free Python tools: pandas, which handles tables of data, and matplotlib, which draws the charts.

1. Type `python3 -m pip install -r requirements.txt` and press Return.
2. Give it a minute to finish.

> You're done when the last line starts with "Successfully installed" or says "Requirement already satisfied."

## Step 5: Build the database and the charts

This is the fun part. One command does everything.

Type `python3 F1/main.py` and press Return.

In a few seconds, you'll watch it create 12 tables, load about 688,000 rows of race data, and draw four charts. The last few lines look like this:

```
Latest season in the data: 2024
Saved driver_standings_2024.png
Saved team_standings_2024.png
Saved points_progression_2024.png
Saved williams_by_season.png
```

> You're done when you see "Saved williams_by_season.png."

## Step 6: Look at your charts

1. Type `open images` and press Return.
2. Finder opens the **images** folder. Double-click any chart.

| Chart | What it shows |
|---|---|
| driver_standings_2024.png | The top 10 drivers in the 2024 championship |
| team_standings_2024.png | Every team in the 2024 constructors' championship |
| points_progression_2024.png | How the top 5 drivers' points built up, race by race |
| williams_by_season.png | Williams's points in every season since 2000 |

The 2024 numbers match the official final standings: Max Verstappen won the drivers' title with 437 points, and McLaren won the constructors' title with 666.

**One thing to keep in mind:** the points system has changed over the years. The biggest change came in 2010, when a win went from 10 points to 25. So when you compare seasons from different eras, compare finishing positions, not raw points.

> You're done when you've opened at least one chart.

## Step 7: Chart any team you like

Williams is my team, but you've got your own. This command draws a chart for any team you name.

1. Type `python3 F1/team_chart.py "McLaren"` and press Return.
2. To start the chart from a different year, add the year at the end, like `python3 F1/team_chart.py "Ferrari" 1958`.
3. Run `open images` again to see your new chart.

A few tips:

- Keep the team name in quotes, especially for names with a space, like "Red Bull."
- If you misspell a name, the program suggests the closest matches.
- The constructors' championship started in 1958, so no team chart goes further back than that.

> You're done when you see a line like "McLaren: 25 seasons, from 2000 to 2024."

## Step 8: Ask your own questions

Your Mac comes with a tool called **sqlite3** that can talk to the database directly. Here's how to open it and ask a question.

1. Type `sqlite3 F1/f1_race_analyzer.db` and press Return.
2. Type `.headers on` and press Return.
3. Type `.mode column` and press Return.
4. Paste one of the questions below and press Return.
5. When you're finished, type `.quit` and press Return.

Every question ends with a semicolon. That's how sqlite3 knows you're done typing.

**Who has won the most races?**

```
SELECT Drivers.forename || ' ' || Drivers.surname AS driver, COUNT(*) AS wins
FROM Results
JOIN Drivers ON Results.driverId = Drivers.driverId
WHERE Results.positionOrder = 1
GROUP BY Results.driverId
ORDER BY wins DESC
LIMIT 5;
```

Lewis Hamilton should be at the top, with 105 wins.

**How many races did a driver win each season?**

```
SELECT Races.year, COUNT(*) AS wins
FROM Results
JOIN Races ON Results.raceId = Races.raceId
JOIN Drivers ON Results.driverId = Drivers.driverId
WHERE Drivers.forename = 'Max' AND Drivers.surname = 'Verstappen'
  AND Results.positionOrder = 1
GROUP BY Races.year
ORDER BY Races.year;
```

Max's best year in the data is 2023, with 19 wins. To look up someone else, change the first and last name.

**Which tracks have hosted the most races?**

```
SELECT Circuits.name AS circuit, Circuits.country, COUNT(*) AS races
FROM Races
JOIN Circuits ON Races.circuitId = Circuits.circuitId
GROUP BY Circuits.circuitId
ORDER BY races DESC
LIMIT 5;
```

Monza in Italy leads the way, with 74 races.

> You're done when you've asked the database at least one question of your own.

## If something goes wrong

| What you see | What's probably happening | What to try |
|---|---|---|
| command not found: python3 | Python isn't installed yet | Go back to Step 1. After installing, close Terminal and open it again. |
| No such file or directory | Terminal isn't in the project folder | Go back to Step 3. |
| No module named 'pandas' (or 'matplotlib') | The tools from Step 4 didn't install | Run the Step 4 command again. |
| externally-managed-environment | Your Mac has a different copy of Python, often from a tool called Homebrew | Type `python3 -m venv .venv` and press Return, then `source .venv/bin/activate` and press Return, then run Step 4 again. In each new Terminal window, run the `source` command again before you start. |
| I can't find the database yet | The database hasn't been built | Run Step 5 first. |
| I couldn't find a team called... | A spelling difference | Use one of the names it suggests, in quotes. |
| sqlite3 shows `...>` and just waits | The question is missing its semicolon | Type `;` and press Return. |

## Where the data comes from

All of the race data comes from the Ergast Motor Racing Database's CSV export, which covers every championship race from 1950 through 2024. The original Ergast service has since been retired, and the Jolpica F1 project carries it on.

Thanks for reading. Now go settle a few arguments with real numbers!

---

© 2026 Michael Dinsmore. This is a fan project, and I'm not affiliated with Formula 1.
