import matplotlib.pyplot as plt
import pandas as pd

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
# 1.1
df = pd.read_csv("iris.csv")
sepal_length_data = df["sepal_length"]
sepal_width_data = df["sepal_width"]
ax1.scatter(sepal_length_data, sepal_width_data, color="g", s=50)
ax1.set_xlabel("Sepal length")
ax1.set_ylabel("Sepal width")
ax1.set_title("Bai 1.1")
ax1.grid(True, linestyle="--", alpha=0.4)


# 1.2
ax2.hist(sepal_length_data, bins=20)
ax2.set_xlabel("Sepal length")
ax2.set_title("Bai 1.2")

plt.tight_layout()
plt.show()
