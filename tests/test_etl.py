from data_pipeline.etl import transform_data

def test_customer_count():
    df = transform_data()
    assert len(df) == 3

def test_revenue_is_positive():
    df = transform_data()
    assert (df["revenue"] >= 0).all()

def test_customer_id_is_unique():
    df = transform_data()
    assert df["customer_id"].is_unique