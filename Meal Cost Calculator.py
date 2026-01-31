# Enter Food Cost
food_cost = float(input("Enter the food cost: $"))

# Calculate Tip at 18%
tip = food_cost * 0.18
# calculate Tax at 7%
tax = food_cost * 0.07  
# Calculate Total Cost

total_cost = food_cost + tip + tax
# Display Results
print (f"Meal Cost: ${food_cost:.2f}")
print (f"Tip: ${tip:.2f}")
print (f"Tax: ${tax:.2f}")
print (f"Total Amount: ${total_cost:.2f}")

