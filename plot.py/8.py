#  Generate a Seaborn heatmap for the correlation 
# matrix of a DataFrame. 

# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# # Create DataFrame
# data = {
#     "Math": [80, 70, 90, 60, 85],
#     "Science": [75, 65, 95, 55, 80],
#     "English": [70, 80, 85, 60, 90]
# }

# df = pd.DataFrame(data)

# # Calculate correlation
# corr = df.corr()

# # Create heatmap
# sns.heatmap(
#     corr,
#     annot=True,
#     cmap="coolwarm",
#     linewidths=0.5
# )

# plt.title("Correlation Heatmap")
# plt.show()