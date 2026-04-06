from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data


def run_pipeline():

    print("Starting insurance data pipeline...\n")

    df = extract_data()

    df = transform_data(df)

    load_data(df)

    print("\nPipeline finished successfully!")


if __name__ == "__main__":
    run_pipeline()