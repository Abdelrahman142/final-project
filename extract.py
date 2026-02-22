import pandas as pd

def ingest_data():
    print("Ingesting data...")
    df = pd.read_csv("talabat_enhanced_orders.csv")
    print(f"Data shape: {df.shape}")
    return df

ingest_data()
