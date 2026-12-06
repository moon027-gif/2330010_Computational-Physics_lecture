import os

os.chdir(os.path.abspath(os.path.dirname(__file__)))

import matplotlib.pyplot as plt

x = []
y = []

with open("OBS_ASOS_DD_20261006142121.csv", "r", encoding="cp949") as f:
    f.readline()
    
    for line in f.readlines():
        items = line.strip().split(",")

        if len(items) < 4:
            continue

        day = float(items[2].split("-")[2])
        temp = float(items[3])

        x.append(day)
        y.append(temp)

if __name__ == "__main__":
    plt.plot(x,y)
    plt.grid(True)
    plt.xlabel("Day (September)")
    plt.ylabel("Average Temperature (°C)")
    plt.show()