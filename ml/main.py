import forecast_models
import demand_forecast

from constants import Model

def main():
    try:
        #selected_model = "test_error"
        # selected_model = Model.LINEAR_REGRESSION
        # selected_model = Model.SUPPORT_VECTOR_REGRESSION
        # selected_model = Model.DECISION_TREE_REGRESSION
        # selected_model = Model.K_NEIGHBORS_REGRESSION
        # selected_model = Model.RANDOM_FOREST_REGRESSION
        selected_model = Model.XGBOOST

        # Used when Train button is pressed
        split_data = True # if False, train on entire dataset, and save the learned model
                          # if True, divide the dataset into train and test, and show evaluation result. learned model is not saved.
        train_test_pct = 0.2    # Training Size
        rand_val = 42    # Randomness
        forecast_models.train_model(selected_model, split_data, train_test_pct, rand_val)

        # Used when Predict button is pressed
        split_data = False
        forecast_models.train_model(selected_model, split_data)
        forecasted_demand = forecast_models.forecast_model(selected_model)


        initial_inventory = 1000
        lead_time = 1
        service_level = 0.95
        holding_cost = 0.1
        stockout_cost = 10
        demand_forecast.optimize_inventory(forecasted_demand, initial_inventory, lead_time, service_level, holding_cost, stockout_cost)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()