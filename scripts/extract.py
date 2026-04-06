import pandas as pd

def extract_data():
    
    file_path = "data/insurance_claims.csv"

    df = pd.read_csv(file_path)

    print("Data successfully loaded from CSV")

    return df