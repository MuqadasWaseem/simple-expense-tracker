import numpy as np
import matplotlib.pyplot as plt
items = ['Burger', 'Fries', 'Roll', 'Chaat', 'Sandwich', 'Shawarma']
sales = [
    [20, 22, 25, 28, 30, 32, 35, 38, 40, 43],  # Burger
    [15, 18, 20, 22, 25, 27, 30, 32, 35, 37],  # Fries
    [12, 15, 17, 20, 22, 25, 27, 30, 32, 35],  # Roll
    [25, 27, 29, 32, 35, 37, 40, 42, 45, 48],  # Chaat
    [10, 12, 15, 17, 20, 22, 24, 27, 29, 31],  # Sandwich
    [18, 20, 23, 25, 28, 30, 33, 35, 38, 40]   # Shawarma
]
total_sales = np.sum(sales, axis=1)
highest_sales= np.max(total_sales)
print("Highest Sales:", highest_sales)
lowest_sales= np.min(total_sales)
print("Lowest Sales:", lowest_sales)
highest_sales_item = items[np.argmax(total_sales)]
print("Item with Highest Sales:", highest_sales_item)
lowest_sales_item = items[np.argmin(total_sales)]
print("Item with Lowest Sales:", lowest_sales_item)
plt.bar(items, total_sales,  color='Pink')
plt.title("Street Food Sales Analysis")
plt.xlabel("Items", color='darkgreen', fontsize=16)
plt.ylabel("Total Sales", color='darkgreen', fontsize=16)
plt.legend()
plt.show()
