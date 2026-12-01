import numpy as np

def optimize_inventory(forecasted_demand: any | None = None, lead_time: float = 1.0, holding_cost: float = 0.0, order_cost: float = 0.0, z_score: float = 0.65):

    # Calculate average demand and standard deviation of demand
    average_demand = forecasted_demand.mean()
    std_demand = forecasted_demand.std()

    # print(f"Avg Demand: {average_demand}, Std Demand: {std_demand}")

    # Calculate the optimal safety stock - Demand variability
    safety_stock = z_score * std_demand["Forecast"].to_numpy() * (lead_time ** 0.5)
    
    # Calculate the reorder point
    reorder_point = (average_demand["Forecast"].to_numpy() * lead_time) + safety_stock

    # Calculate economic order quantity (eoq) -> zero stockouts
    # with stockouts multiply by ((holding_cost + stockout_cost) / stockout_cost) ** 0.5
    eoq = ((2 * order_cost * average_demand["Forecast"].to_numpy()) / holding_cost) ** 0.5

    print("Economic Order Quantity: ", eoq)
    print("Reorder Point: ", reorder_point)
    print("Safety Stock: ", safety_stock)
    print("===========\n")
    # print(forecasted_demand)

# def optimize_inventory(forecasted_demand=0, initial_inventory=0, lead_time=1, service_level=0.95, holding_cost=0.0, stockout_cost=0.0):

#     # Calculate the optimal order quantity using the Newsvendor formula
#     z = np.abs(np.percentile(forecasted_demand, 100 * (1 - service_level)))
#     order_quantity = np.ceil(forecasted_demand.mean() + z).astype(int)

#     # Calculate the reorder point
#     reorder_point = forecasted_demand.mean() * lead_time + z

#     # Calculate the optimal safety stock
#     safety_stock = reorder_point - forecasted_demand.mean() * lead_time

#     # Calculate the total cost (holding cost + stockout cost)
#     total_holding_cost = holding_cost * (initial_inventory + 0.5 * order_quantity)
#     total_stockout_cost = stockout_cost * np.maximum(0, forecasted_demand.mean() * lead_time - initial_inventory)

#     # Calculate the total cost
#     total_cost = total_holding_cost + total_stockout_cost

#     print("Optimal Order Quantity: ", order_quantity)
#     print("Reorder Point: ", reorder_point)
#     print("Safety Stock: ", safety_stock)
#     print("Total Cost: ", total_cost)
#     print("===========\n")
#     print(forecasted_demand)
