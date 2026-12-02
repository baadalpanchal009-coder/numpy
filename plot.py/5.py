#  How do you create subplots in Matplotlib? Explain with code? 
import matplotlib.pyplot as plt

# 
# plt.figure(figsize=(10, 6))

# # First subplot (2 rows, 2 columns, position 1)
# plt.subplot(2, 2, 1)
# plt.plot([1, 2, 3], [10, 20, 30], color="red")
# plt.title("Line Chart")

# # Second subplot
# plt.subplot(2, 2, 2)
# plt.bar(["A", "B", "C"], [20, 30, 40], color="green")
# plt.title("Bar Chart")

# # Third subplot
# plt.subplot(2, 2, 3)
# plt.scatter([1, 2, 3], [5, 10, 15], color="blue")
# plt.title("Scatter Plot")

# # Fourth subplot
# plt.subplot(2, 2, 4)
# plt.pie([40, 30, 30], labels=["A", "B", "C"], autopct="%1.1f%%")
# plt.title("Pie Chart")

# plt.tight_layout()
# plt.show()