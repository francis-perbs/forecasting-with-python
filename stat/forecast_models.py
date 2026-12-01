import db_queries
import data_processes
import polars as pl

from constants import Model
from sklearn.model_selection import train_test_split

def train_model(learn_model: Model, test_pct: float = 0.1, random_val: int = 42):
    conn = None
    try:
        conn = db_queries.connect_to_duckdb("retail_data.db", read_only=True)

        df = data_processes.check_for_nulls(conn, "international_airline_passengers")

        # df = pl.read_csv("international-airline-passengers.csv", index_col="Month", parse_dates=True)
        # df = df.rename({
        #     "International airline passengers: monthly totals in thousands. Jan 49 ? Dec 60":"Thousands Passengers"
        # })

        ## TODO: add logic to group by product ID
        ## when doing forecasting if group by has value
        ## train, forecast and optimize by group

        df = df.with_columns(
            pl.col("Month").str.to_date("%Y-%m")
        )

        df = df.sort("Month")

        train, test = train_test_split(df, test_size=test_pct, random_state=random_val)

        match learn_model:
            case Model.ARIMA:
                data_processes.train_arima(train["Thousands Passengers"], train, test, train_mode=True)

            case Model.SARIMA:
                data_processes.train_sarima(train["Thousands Passengers"], train, test, train_mode=True)

            case Model.SARIMAX:
                data_processes.train_sarimax(train["Thousands Passengers"], train, test, train_mode=True)

            case _:
                raise ValueError("No valid model found.")
            
    finally:
        if conn is not None:
            conn.close()

def forecast_model(predict_model: Model, forecast_steps, freq):
    conn = None
    try:
        # Connect to DuckDB
        db_name = "retail_data.db"
        conn = db_queries.connect_to_duckdb(db_name, read_only=False)

        # Use DuckDB upload table
        ## TODO: Update once on prod
        table_name = "international_airline_passengers"
        df = data_processes.check_for_nulls(conn, table_name)
    
        # df = pl.read_csv("international-airline-passengers.csv", index_col="Month", parse_dates=True)
        # df = df.rename({
        #     "International airline passengers: monthly totals in thousands. Jan 49 ? Dec 60":"Thousands Passengers"
        # })
    
        ## TODO: add logic to group by product ID
        ## when doing forecasting and inventory optimization
    
        df = df.with_columns(
            # pl.col("Month").str.to_date("%Y-%m-%d")
            pl.col("Month").str.to_date("%Y-%m")
        )
    
        df = df.sort("Month")
        
        forecast_result = data_processes.forecast(df, predict_model, forecast_steps, freq)

        table_name_result = table_name + "_forecast_result"
        db_queries.update_all_records(conn, table_name_result, forecast_result)

        # return forecast_result['Forecast']
        return forecast_result
    
    finally:
        if conn is not None:
            conn.close()
