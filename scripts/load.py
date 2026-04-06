import sqlite3

def load_data(df):

    print("Loading data into database...")

    connection = sqlite3.connect("insurance.db")

    df.to_sql(
        "insurance_claims",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Data loaded into insurance.db")