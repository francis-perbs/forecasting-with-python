import duckdb

def connect_to_duckdb(db_name, read_only = True):
    return duckdb.connect(db_name, read_only = read_only)

def get_all_records(conn, table_name):
    return conn.sql(f"select * from {table_name}").pl()

def update_all_records(conn, table_name, df_ml_forecast):
    query = f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM df_ml_forecast"
    conn.execute(query)
