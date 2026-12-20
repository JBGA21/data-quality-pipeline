import pandas as pd

def transform_data():
    data = {
        "customer_id": [1, 2, 3],
        "name": ["John", "Maria", "Peter"],
        "revenue": [100, 200, 300]
    }

    df = pd.DataFrame(data)

    # Data quality validation
    assert df["customer_id"].notnull().all()
    assert df["revenue"].notnull().all()
    assert (df["revenue"] > 0).all()

    return df

if __name__ == "__main__":
    df = transform_data()

    print("ETL executed successfully!")
    print(df)