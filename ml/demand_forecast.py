import numpy as np
from scipy.stats import norm

def optimize_inventory(forecasted_demand=0, initial_inventory=0, lead_time=1, service_level=0.95, holding_cost=0.0, stockout_cost=0.0):
    # Calculate the optimal order quantity using the Newsvendor formula
    z = np.abs(np.percentile(forecasted_demand, 100 * (1 - service_level)))
    order_quantity = np.ceil(forecasted_demand.mean() + z * forecasted_demand.std()).astype(int)

    # Calculate the reorder point
    # reorder_point = forecasted_demand.mean() * lead_time + z
    reorder_point = (forecasted_demand.mean() * lead_time) + (z * (forecasted_demand.std() * (lead_time ** 0.5)))

    # Calculate the optimal safety stock
    safety_stock = reorder_point - forecasted_demand.mean() * lead_time

    ## Calculate the total cost (holding cost + stockout cost)
    # total_holding_cost = holding_cost * (initial_inventory + 0.5 * order_quantity)
    # total_stockout_cost = stockout_cost * np.maximum(0, forecasted_demand.mean() * lead_time - initial_inventory)

    ## Calculate the total cost
    # total_cost = total_holding_cost + total_stockout_cost

    print("Optimal Order Quantity: ", order_quantity)
    print("Reorder Point: ", reorder_point)
    print("Safety Stock: ", safety_stock)
    # print("Total Cost: ", total_cost)
    print("===========\n")
    # print(forecasted_demand)

# normal distribution
# def optimize_inventory(forecasted_demand=0, lead_time=1, c_u=0, c_o=0):    
#     # c_u = item_price - item_cost
#     # c_o = item_cost - salvage_price
#     z = c_u / (c_u + c_o)
#     order_quantity = norm.ppf(z, loc=forecasted_demand.mean(), scale=forecasted_demand.std())

#     # Calculate the reorder point
#     # reorder_point = forecasted_demand.mean() * lead_time + z
#     reorder_point = (forecasted_demand.mean() * lead_time) + (z * (forecasted_demand.std() * (lead_time ** 0.5)))

#     # Calculate the optimal safety stock
#     safety_stock = reorder_point - forecasted_demand.mean() * lead_time

#     ## Calculate the total cost (holding cost + stockout cost)
#     # total_holding_cost = holding_cost * (initial_inventory + 0.5 * order_quantity)
#     # total_stockout_cost = stockout_cost * np.maximum(0, forecasted_demand.mean() * lead_time - initial_inventory)

#     ## Calculate the total cost
#     # total_cost = total_holding_cost + total_stockout_cost

#     print("Optimal Order Quantity: ", order_quantity)
#     print("Reorder Point: ", reorder_point)
#     print("Safety Stock: ", safety_stock)
#     # print("Total Cost: ", total_cost)
#     print("===========\n")
#     print(forecasted_demand)

# # discrete distribution
# def optimize_inventory(forecasted_demand=0, lead_time=1, c_u=0, c_o=0): 
#     # demand_probabilities: dict where key = demand quantity, value = probability   
#     # c_u = item_price - item_cost
#     # c_o = item_cost - salvage_price
#     z = c_u / (c_u + c_o)

#     # Sort demands sequentially
#     sorted_demands = sorted(demand_probabilities.items())

#     # probability computation
#     # probability = norm.cdf(target_demand, loc=forecasted_demand.mean(), scale=forecasted_demand.std())

#     cumulative_prob = 0.0
#     for quantity, prob in sorted_demands:
#         cumulative_prob += prob
#         # Stock up to the first point where cumulative probability >= critical ratio
#         if cumulative_prob >= z:
#             return {
#                 "Critical Ratio": round(z, 4),
#                 "Optimal Order Quantity": quantity,
#                 "Met at Cumulative Prob": round(cumulative_prob, 4)
#             }

#     order_quantity = norm.ppf(z, loc=forecasted_demand.mean(), scale=forecasted_demand.std())

#     # Calculate the reorder point
#     # reorder_point = forecasted_demand.mean() * lead_time + z
#     reorder_point = (forecasted_demand.mean() * lead_time) + (z * (forecasted_demand.std() * (lead_time ** 0.5)))

#     # Calculate the optimal safety stock
#     safety_stock = reorder_point - forecasted_demand.mean() * lead_time

#     ## Calculate the total cost (holding cost + stockout cost)
#     # total_holding_cost = holding_cost * (initial_inventory + 0.5 * order_quantity)
#     # total_stockout_cost = stockout_cost * np.maximum(0, forecasted_demand.mean() * lead_time - initial_inventory)

#     ## Calculate the total cost
#     # total_cost = total_holding_cost + total_stockout_cost

#     print("Optimal Order Quantity: ", order_quantity)
#     print("Reorder Point: ", reorder_point)
#     print("Safety Stock: ", safety_stock)
#     # print("Total Cost: ", total_cost)
#     print("===========\n")
#     print(forecasted_demand)
