import pandas as pd

def test_etl_output_exists():
    df = pd.read_csv("output/customers.csv")
    
    assert not df.empty


def test_etl_output_has_three_customers():
    df = pd.read_csv("output/customers.csv")

    assert len(df) == 3


def test_etl_output_has_required_columns():
    df = pd.read_csv("output/customers.csv")

    expected_columns = ["customer_id", "name", "revenue"]

    assert list(df.columns) == expected_columns