import pyodbc

from trans import prosses_data
from db_conn import connect_to_sql
from extract import ingest_data
def load_data(df):
    conn = connect_to_sql()
    cursor = conn.cursor()
    print("Connected to SQL Server")

    # Drop table if exists
    cursor.execute("""
    IF OBJECT_ID('orders', 'U') IS NOT NULL
        DROP TABLE orders;
    """)
    conn.commit()

    # Create table
    create_table_query = """
    CREATE TABLE orders (
        order_id INT PRIMARY KEY,
        user_id VARCHAR(20) NOT NULL,
        restaurant_id INT NOT NULL,
        driver_id INT,
        item_name VARCHAR(255) NOT NULL,
        quantity INT NOT NULL CHECK (quantity > 0),
        total_price DECIMAL(12,2) NOT NULL,
        order_time DATETIME2 NOT NULL,
        delivery_time DATETIME2,
        delivery_duration_minutes INT,
        city VARCHAR(100),
        payment_method VARCHAR(50),
        order_status VARCHAR(50),
        driver_vehicle VARCHAR(50),
        restaurant_lat FLOAT,
        restaurant_lon FLOAT,
        customer_lat FLOAT,
        customer_lon FLOAT,
        driver_lat FLOAT,
        driver_lon FLOAT,
        delivery_distance_km FLOAT,
        traffic_level VARCHAR(20),
        driver_availability VARCHAR(20)
    );
    """
    cursor.execute(create_table_query)
    conn.commit()
    print("Table created")

    # Insert
    insert_query = """
    INSERT INTO orders VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    );
    """
    data = [tuple(row) for row in df.to_numpy()]
    cursor.fast_executemany = True
    cursor.executemany(insert_query, data)
    conn.commit()
    conn.close()
    print(" Data loaded successfully")

df_raw = ingest_data()
df_clean = prosses_data(df_raw)
load_data(df_clean)