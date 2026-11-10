import matplotlib.pyplot as plt
import pandas as pd

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12, 3))

# 2.1
df2 = pd.read_csv("company-sales_data.csv")
total_profit_data = df2["total_profit"]
month_number_data = df2["month_number"]
ax1.plot(month_number_data, total_profit_data, marker="o", color="red")
ax1.set_xticks(month_number_data)
ax1.set_title("Bai 2.1")
ax1.set_ylabel("Total profit")
ax1.set_xlabel("Month")
ax1.grid(True, linestyle="--", alpha=0.4)
# 2.2
toothpaste_data = df2["toothpaste"]
ax2.scatter(month_number_data, toothpaste_data, color="brown")
ax2.set_xticks(month_number_data)
ax2.grid(True, linestyle="--", alpha=0.4)
ax2.set_title("Bai 2.2")
ax2.set_ylabel("Toot hpaste")
ax2.set_xlabel("Month")
# 2.3
facecream_sales = df2["facecream"]
facewash_sales = df2["facewash"]
ax3.set_xlabel("Month")
ax3.bar(month_number_data, facecream_sales, color="orange", label="Facecream")
ax3.bar(month_number_data, facewash_sales, color="purple", label="Facewash")
ax3.set_title("Bai 2.3")
ax3.legend()
plt.tight_layout()
plt.show()
