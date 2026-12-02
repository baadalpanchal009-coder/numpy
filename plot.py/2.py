# Create a bar chart to visualize the sales data for different products.
#     (Take the sales data from Kaggle)

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load Kaggle dataset
# df = pd.read_csv("Sample - Superstore.csv", encoding="latin-1")

# # Calculate total sales by product category
# sales = df.groupby("Category")["Sales"].sum()

# # Create bar chart
# plt.figure(figsize=(8, 5))

# plt.bar(
#     sales.index,
#     sales.values,
#     color=["red", "green", "blue"],
#     edgecolor="black"
# )

# plt.title("Sales by Product Category")
# plt.xlabel("Products")
# plt.ylabel("Total Sales")

# # Display sales values
# plt.bar_label(plt.gca().containers[0], fmt="%.0f")

# plt.show()