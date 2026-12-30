import numpy as np


sales_data = np.array([
     [2000, 15000, 14000],
    [8000, 9500, 11000],
    [7800, 5000, 12000],
    [4567, 8888, 7777]
])
print("Shape: ", np.shape(sales_data))

after_vat = np.round(sales_data/1.19, 2)
print("After Vat: ", after_vat)

total_revenue_per_store = after_vat.sum(axis=1)
average_revenue_per_month = after_vat.mean(axis=0)
print(f"Total revenue per store: ", total_revenue_per_store)
print(f"Average revenue per month: ", average_revenue_per_month)

big_monthly_figures = after_vat[after_vat > 11000]
print("Big_monthly_figures: ",big_monthly_figures)
