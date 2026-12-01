import forecast_models
import demand_forecast
import polars as pl

from constants import Model

def main():
    try:
        test_pct = 0.2
        rand_val =42

        # print("ARIMA")
        # selected_model = Model.ARIMA
        # forecast_models.train_model(selected_model, test_pct, rand_val)
        # print("===========\n")

        # print("SARIMA")
        # selected_model = Model.SARIMA
        # forecast_models.train_model(selected_model, test_pct, rand_val)
        # print("===========\n")

        # print("SARIMAX")
        # selected_model = Model.SARIMAX
        # forecast_models.train_model(selected_model, test_pct, rand_val)
        # print("===========\n")

        selected_model = Model.ARIMA
        forecast_steps = 24
        freq = "1mo" # 1 month, available options: 1d, 1w, 1mo, 1q, 1y
        forecasted_demand = forecast_models.forecast_model(selected_model, forecast_steps, freq)

        print(forecasted_demand)

        quarterly_demand = forecasted_demand.group_by_dynamic('Month', every='1q', group_by=None).agg(pl.col('Forecast').sum().alias('Quarterly Demand'))
        print(quarterly_demand)

        yearly_demand = forecasted_demand.group_by_dynamic('Month', every='1y', group_by=None).agg(pl.col('Forecast').sum().alias('Yearly Demand'))
        print(yearly_demand)

        lead_time = 1
        holding_cost = 0.1
        order_cost = 10
        z_score = 1.65  # z-score for 95% service level
        demand_forecast.optimize_inventory(forecasted_demand, lead_time, holding_cost, order_cost, z_score)

    except Exception as e:
        # All error goes here
        # Show this in Message Info
        
        print(f"Error: {e}")

if __name__ == "__main__":
    main()