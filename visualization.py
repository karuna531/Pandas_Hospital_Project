import matplotlib.pyplot as plt
plt.show()
x =["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
Y = [20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000]
plt.figure(figsize=(12, 6), dpi=100)
plt.bar(x, Y)
plt.title("Revenue by Department")
plt.xlabel("Department")
plt.ylabel("Revenue")
plt.tight_layout()    # Adjust layout
plt.show()
