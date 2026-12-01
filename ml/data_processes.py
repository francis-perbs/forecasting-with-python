import numpy as np
import polars as pl
import sys

import db_queries

from tabulate import tabulate
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

def evaluate_model(model_name, model, x_train, y_train, x_test, y_test):
    # Calculate metrics
    train_r2 = model.score(x_train, y_train)

    # Predict the outcome
    y_pred = model.predict(x_test)

    y_pred = pl.DataFrame({"Prediction": y_pred})
    #print(f"Prediction: {y_pred}")
    #print(f"Expected: {y_test}")

    test_r2 = r2_score(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)

    # Prepare the table data
    metrics = [
        ["Training R² Score", f"{train_r2:.4f}"],
        ["Testing R² Score", f"{test_r2:.4f}"],
        ["Mean Squared Error (MSE)", f"{mse:.2f}"],
        ["Root Mean Squared Error (RMSE)", f"{rmse:.2f}"],
        ["Mean Absolute Error (MAE)", f"{mae:.2f}"],
    ]

    # Print the table
    print(tabulate(metrics, headers=[f"{model_name} Metric", "Value"], tablefmt="grid"))

    ## save_metrics_to_table(train_r2, test_r2, mse, rmse, mae)

def check_for_nulls(conn, table_name):
    df = db_queries.get_all_records(conn, table_name)
    #df = conn.sql("select * from retail_store_inventory").pl()
    #df.glimpse()

    ## Check for null values in dataset and exit
    # has_any_nulls = df.unpivot().select(pl.col("value").is_null().any()).item()
    # if has_any_nulls: # returns True or False
    has_any_nulls = any(df.select(pl.all().is_null().any()).row(0))
    if has_any_nulls: # returns True or False
        # print("Warning: Null values found in the dataset", file=sys.stderr)
        # sys.exit(0) # exist with success status
        raise ValueError("Null values found in the dataset")

    return df

def save_metrics_to_table(train_r2, test_r2, mse, rmse, mae):
    # call frappe and save values to child doctype
    None

# def save_prediction_to_db(conn, table_name, df_forecast):
#     db_queries.update_all_records(conn, table_name, df_forecast)
