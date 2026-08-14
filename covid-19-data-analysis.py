




import pandas as pd
import matplotlib.pyplot as plt

FILE = "covid_data.csv"
RAW_COLUMNS = ["Date", "Country", "Confirmed", "Recovered", "Deaths"]

print("""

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
""")

def main():
    df = load_data()

    while True:
        print()
        print("*"*60)
        print()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                view_all_records(df)
            elif choice == "2":
                global_summary(df)
            elif choice == "3":
                country_wise_analysis(df)
            elif choice == "4":
                top_5_affected(df)
            elif choice == "5":
                recovery_death_rate(df)
            elif choice == "6":
                date_wise_trend(df)
            elif choice == "7":
                visualize_data(df)
            elif choice == "8":
                print("Exiting program...")
                break
            else:
                print("Invalid choice! Please enter a number between 1-8.")
        except Exception as e:
            print(f"\nSomething went wrong: {e}")
            print("Please try again.")


def load_data():
    try:
        df = pd.read_csv(FILE)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        print(f"\n'{FILE}' not found or empty. Please add COVID data to this file first.")
        df = pd.DataFrame(columns=RAW_COLUMNS)
        df.to_csv(FILE, index=False)

    if not df.empty:
        df["Confirmed"] = pd.to_numeric(df["Confirmed"], errors="coerce")
        df["Recovered"] = pd.to_numeric(df["Recovered"], errors="coerce")
        df["Deaths"] = pd.to_numeric(df["Deaths"], errors="coerce")
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    return df


def view_all_records(df):
    if df.empty:
        print("\nNo COVID data found. Please add data to the CSV file.")
        return
    print(f"\nAvailable columns: {list(df.columns)}\n")
    print(df.to_string(index=False))


def global_summary(df):
    if df.empty:
        print("\nNo COVID data found.")
        return

    total_confirmed = df["Confirmed"].sum()
    total_recovered = df["Recovered"].sum()
    total_deaths = df["Deaths"].sum()

    print("\n--- Global Summary (across all records) ---")
    print(f"Total Confirmed: {total_confirmed:,}")
    print(f"Total Recovered: {total_recovered:,}")
    print(f"Total Deaths: {total_deaths:,}")


def country_wise_analysis(df):
    if df.empty:
        print("\nNo COVID data found.")
        return

    country = input("Enter Country: ").strip()
    country_df = df[df["Country"].str.lower() == country.lower()]

    if country_df.empty:
        print(f"No records found for '{country}'.")
        return

    latest = country_df.sort_values(by="Date").iloc[-1]

    print(f"\nCountry: {latest['Country']}")
    print(f"Latest Date: {latest['Date'].date()}")
    print(f"Confirmed: {latest['Confirmed']:,}")
    print(f"Recovered: {latest['Recovered']:,}")
    print(f"Deaths: {latest['Deaths']:,}")


def top_5_affected(df):
    if df.empty:
        print("\nNo COVID data found.")
        return

    latest_per_country = df.sort_values(by="Date").groupby("Country").tail(1)
    top5 = latest_per_country.nlargest(5, "Confirmed")[["Country", "Confirmed"]]

    print("\n--- Top 5 Most Affected Countries (latest Confirmed count) ---")
    print(top5.to_string(index=False))


def recovery_death_rate(df):
    if df.empty:
        print("\nNo COVID data found.")
        return

    latest_per_country = df.sort_values(by="Date").groupby("Country").tail(1)

    print("\n--- Recovery Rate & Death Rate (latest record per country) ---")
    for _, row in latest_per_country.iterrows():
        recovery_rate = round((row["Recovered"] / row["Confirmed"]) * 100, 2)
        death_rate = round((row["Deaths"] / row["Confirmed"]) * 100, 2)
        print(f"{row['Country']}: Recovery {recovery_rate}%, Death {death_rate}%")


def date_wise_trend(df):
    if df.empty:
        print("\nNo COVID data found.")
        return

    country = input("Enter Country: ").strip()
    country_df = df[df["Country"].str.lower() == country.lower()].sort_values(by="Date")

    if country_df.empty:
        print(f"No records found for '{country}'.")
        return

    print(f"\n--- Date-wise Trend: {country} ---")
    for _, row in country_df.iterrows():
        print(f"{row['Date'].date()} -> Confirmed: {row['Confirmed']:,}, Recovered: {row['Recovered']:,}, Deaths: {row['Deaths']:,}")


def visualize_data(df):
    if df.empty:
        print("\nNo COVID data found. Nothing to visualize.")
        return

    latest_per_country = df.sort_values(by="Date").groupby("Country").tail(1)
    top5 = latest_per_country.nlargest(5, "Confirmed")

    plt.bar(top5["Country"], top5["Confirmed"], color="skyblue")
    plt.xlabel("Country")
    plt.ylabel("Confirmed Cases")
    plt.title("COVID-19 Data Analysis - Top Affected Countries (Latest)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()






