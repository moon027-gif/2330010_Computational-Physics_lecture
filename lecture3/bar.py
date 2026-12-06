import os

os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt("bar.csv", delimiter=",", dtype=None, encoding="utf-8")
countries = [row[0].strip() for row in data]
capacities = [float(row[1]) for row in data]

plt.bar(countries, capacities, color='k') 
plt.xticks(np.arange(len(countries)), countries, rotation=45, ha='right')
plt.ylim(0,250)
plt.title("Capacity of each country")
plt.xlabel("Country")
plt.ylabel("Power Generation Capacity (GW)")
plt.grid()
plt.show()