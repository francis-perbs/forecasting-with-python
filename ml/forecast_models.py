import sys
import joblib
import polars as pl

import db_queries
import data_processes

from data_processes import evaluate_model
from constants import Model

from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR  
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder, LabelEncoder
from sklearn.model_selection import train_test_split

def train_model(learn_model: Model, split_data = False, train_test_pct = None, rand_val = 42):
    conn = None
    try:
        # Connect to DuckDB
        db_name = "retail_data.db"
        conn = db_queries.connect_to_duckdb(db_name, read_only = True)

        # Use DuckDB table name
        table_name = "retail_store_inventory"
        d_historical = data_processes.check_for_nulls(conn, table_name)

        # Use column for prediction
        col_pred = "Demand Forecast"
        y = d_historical.select(col_pred)
        x = d_historical.drop(col_pred)

        # By default, use all columns from db table
        # If cols for analysis has values, use it instead of all columns

        # col_use = ["Category", "Sales", "Order ID"]
        # x = d_historical.select(col_use)

        ## Split the data to train and test
        x_train = y_train = x_test = y_test = None

        if split_data:
        #train_test_pct = 0.2
        #rand_val = 42
            x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=train_test_pct, random_state=rand_val)
            y_train = y_train.to_series()

        ## Fit transform training data
        # get value from field
        numerical_cols = ["Inventory Level", "Units Sold", "Units Ordered", "Price", "Discount", "Holiday/Promotion", "Competitor Pricing"]
        categorical_cols = ["Category", "Region", "Weather Condition", "Seasonality"]

        # Use ColumnTransformer to handle different feature types at once
        preprocessor = ColumnTransformer(
            transformers=[
                ('num', StandardScaler(), numerical_cols),        # Scale numbers
                ('cat', OneHotEncoder(), categorical_cols)         # Encode feature categories
            ]
        )

        #x_train = preprocessor.fit_transform(x_train)

        ## Use LabelEncoder separately for the final output column only
        ## convert text categories to numerical values
        #target_encoder = LabelEncoder()
        #y_transformed = target_encoder.transform(y)

        ## TODO: Transform test data using fitted parameters
        #x_test = preprocessor.transform(x_test)

        model_name = None
        selected_model = None
        match learn_model:
            case Model.LINEAR_REGRESSION:
                # Linear Regression
                model_name = "Linear_Regression"
                selected_model = LinearRegression()

            case Model.SUPPORT_VECTOR_REGRESSION:
                # Support Vector Regression
                model_name = "Support_Vector_Regression"
                selected_model = SVR()
                
            case Model.DECISION_TREE_REGRESSION:
                # Decision Tree Regressor
                model_name = "Decision_Tree_Regression"
                selected_model = DecisionTreeRegressor()

            case Model.K_NEIGHBORS_REGRESSION:
                # K Neighbors Regressor
                model_name = "K_Neighbors_Regression"
                selected_model = KNeighborsRegressor()

            case Model.RANDOM_FOREST_REGRESSION:
                # get params from field params

                # Random Forest Regressor
                model_name = "Random_Forest_Regression"
                selected_model = RandomForestRegressor(n_estimators=100, max_depth=20)

            case Model.XGBOOST:
                # get params from field params

                # XGBoost
                model_name = "XGBoost_Regression"
                selected_model = xgb.XGBRegressor(objective="reg:squarederror",
                                                  n_estimators=1000,
                                                  max_depth=3,
                                                  learning_rate=0.01)

            case _:
                raise ValueError("No valid model found.")

        model = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', selected_model)
            ])

        if split_data:
            model.fit(x_train, y_train)

            # Evaluate the model
            evaluate_model(model_name, model, x_train, y_train, x_test, y_test)
        else:
            model.fit(x, y)

            # Export trained model
            joblib.dump(model, f"{model_name}.pkl")

    finally:
        if conn is not None:
            # Close the connection to DuckDB
            conn.close()

def forecast_model(learn_model: Model):
    conn = None
    try:
        # Connect to DuckDB
        db_name = "retail_data.db"
        conn = db_queries.connect_to_duckdb(db_name, read_only = False)

        # Use DuckDB upload table
        ## TODO: Update once on prod
        table_name = "retail_store_inventory_predict"
        df_ml_forecast = data_processes.check_for_nulls(conn, table_name)

        # Use column for prediction
        # if col exists drop it
        df_ml_forecast = df_ml_forecast.drop("Demand Forecast")

        d_prediction = None
        match learn_model:
            case Model.LINEAR_REGRESSION:
                model_name = "Linear_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)

            case Model.SUPPORT_VECTOR_REGRESSION:
                model_name = "Support_Vector_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)

            case Model.DECISION_TREE_REGRESSION:
                model_name = "Decision_Tree_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)

            case Model.K_NEIGHBORS_REGRESSION:
                model_name = "K_Neighbors_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)

            case Model.RANDOM_FOREST_REGRESSION:
                model_name = "Random_Forest_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)

            case Model.XGBOOST:
                model_name = "XGBoost_Regression"
                model = joblib.load(f"{model_name}.pkl")

                d_prediction = model.predict(df_ml_forecast)
            
            case _:
                raise ValueError("No valid model found.")

        # replace alias with value from col for prediction
        df_ml_forecast = df_ml_forecast.with_columns(pl.Series(d_prediction).alias("Demand Forecast"))

        # df_ml_forecast.write_database(
        #     table_name = table_name,
        #     connection = db_name,
        #     engine = "adbc",
        #     if_table_exists = "replace" # Options: fail, replace, append
        # )

        # data_processes.save_prediction_to_db(conn, table_name, df_ml_forecast)
        db_queries.update_all_records(conn, table_name, df_ml_forecast)

        return d_prediction

    finally:
        if conn is not None:
            # Close the connection to DuckDB
            conn.close()