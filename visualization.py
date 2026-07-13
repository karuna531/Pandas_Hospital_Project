import matplotlib.pyplot as plt
plt.show()
x =["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
Y = [20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000]
z = [10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000]
plt.figure(figsize=(12, 6), dpi=100)
plt.bar(x, Y)
plt.title("Revenue by Department")
plt.xlabel("Department")
plt.ylabel("Revenue")
plt.tight_layout()    # Adjust layout
plt.figure(figsize=(12, 6), dpi=100)
plt.plot(x, Y, marker='*', linestyle='-', color='blue', linewidth=2,markersize=10, markeredgecolor="red", label='Revenue')
plt.title("Revenue by Department")
plt.xlabel("Department")
plt.ylabel("Revenue")
plt.grid()
plt.plot(x,z, marker='o', linestyle='-', color='green', linewidth=2,markersize=10, markeredgecolor="black", label='Expenses')
plt.legend()
plt.show()

