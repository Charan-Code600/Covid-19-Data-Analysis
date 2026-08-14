




# 🦠 COVID-19 Data Analysis

A menu-driven command-line application built with **Python** and **Pandas** that analyzes COVID-19 case data across countries — global summaries, country-wise breakdowns, recovery/death rates, and case trends over time.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

---

## 🚀 Overview

COVID-19 Data Analysis is a lightweight, terminal-based analytics tool for exploring time-series case data across countries. It turns a raw CSV of periodic case counts into instant insights — global totals, a country's latest case snapshot, the most affected countries, recovery and death rates, and how a country's numbers have trended over time.

Since the dataset contains multiple dated records per country, most snapshot-style features (Top 5, Recovery/Death Rate) intentionally use each country's **most recent record** rather than summing across dates — summing would double-count the same cases across weeks. The trend feature is the exception, showing the full history by design.

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | 👀 **View All Records** | Displays the complete dataset |
| 2 | 🌍 **Global Summary** | Total Confirmed, Recovered, and Deaths across all records |
| 3 | 🔍 **Country-wise Analysis** | Latest snapshot for any country |
| 4 | 🏆 **Top 5 Most Affected Countries** | Ranks countries by latest confirmed case count |
| 5 | 📊 **Recovery & Death Rate** | Percentage rates per country, based on the latest record |
| 6 | 📈 **Date-wise Trend** | Full case history for a chosen country over time |
| 7 | 📉 **Visualize Data** | Bar chart of the top 5 most affected countries |

---

## 🛠️ Tech Stack

- **Python 3** — core logic
- **Pandas** — grouped aggregation, ranking & time-based analysis (`groupby`, `tail`, `nlargest`, `to_datetime`)
- **Matplotlib** — data visualization

---

## 🧠 What Makes This Robust

- ✅ **Auto-recovery** — missing or empty `covid_data.csv` is detected and handled gracefully instead of crashing
- ✅ **Correct numeric & date parsing** — `Confirmed`, `Recovered`, `Deaths`, and `Date` are explicitly coerced to their proper types on load, preventing silent aggregation errors
- ✅ **Accurate latest-snapshot logic** — Top 5, Recovery/Death Rate, and the chart all use each country's most recent record instead of double-counting across dates
- ✅ **Case-insensitive country lookup** — works regardless of how the country name is typed
- ✅ **Graceful unknown-country handling** — searching for a country not in the dataset returns a clear message instead of an error
- ✅ **Empty-data handling** — every feature checks for missing data first and responds with a clear message
- ✅ **Full exception handling** — every menu action is wrapped so unexpected errors never crash the session

---

## 💻 Sample Run

```
************************************************
╔══════════════════════════════════════════════╗
║          COVID-19 DATA ANALYSIS              ║
╚══════════════════════════════════════════════╝
************************************************

    View All Records               enter ---> 1
    Global Summary                 enter ---> 2
    Country-wise Analysis          enter ---> 3
    Top 5 Most Affected Countries  enter ---> 4
    Recovery & Death Rate          enter ---> 5
    Date-wise Trend (Country)      enter ---> 6
    Visualize Data (Chart)         enter ---> 7
    Exit                           enter ---> 8

************************************************

Enter your choice: 4

--- Top 5 Most Affected Countries (latest Confirmed count) ---
      Country  Confirmed
United States      90000
        India      88000
       Brazil      50000
      Germany      28000
        Italy      22000
```

---

## ⚙️ Getting Started

**1. Install dependencies:**
```bash
pip install pandas matplotlib
```

**2. Run the program:**
```bash
python covid_data_analysis.py
```

Make sure `covid_data.csv` is present in the same folder, with the following columns:
`Date, Country, Confirmed, Recovered, Deaths`

---

## 📁 Project Structure

```
📦 covid-19-data-analysis
 ┣ 📜 covid_data_analysis.py   # Main application
 ┣ 📜 covid_data.csv           # COVID case dataset
 ┗ 📜 README.md                # You are here
```

---

## 🧪 Testing

This project was manually tested end-to-end, covering:
- Data loading and column integrity
- Global summary and country-wise snapshot accuracy
- Top 5 affected countries ranking (latest data only, verified against raw records)
- Recovery and death rate calculations
- Date-wise trend accuracy across multiple weeks
- Case-insensitive and unknown-country lookups
- Chart rendering across all top countries
- Empty-dataset handling across every menu option
- Invalid menu choices

---

## 👤 Author

**Charan**
Self-taught Python & Data Analysis Developer | Building real-world projects on the path to AI/ML freelancing

🔗 [GitHub](https://github.com/Charan-Code600)




