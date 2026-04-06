def transform_data(df):

    print("Starting data transformation...")

    # remove duplicate rows
    df = df.drop_duplicates()

    # remove missing values
    df = df.dropna()

    # create new BMI category column
    df["bmi_category"] = "unknown"

    df.loc[df["bmi"] < 18.5, "bmi_category"] = "underweight"
    df.loc[(df["bmi"] >= 18.5) & (df["bmi"] < 25), "bmi_category"] = "normal"
    df.loc[(df["bmi"] >= 25) & (df["bmi"] < 30), "bmi_category"] = "overweight"
    df.loc[df["bmi"] >= 30, "bmi_category"] = "obese"

    print("Transformation complete")

    return df