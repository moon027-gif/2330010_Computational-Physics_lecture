import matplotlib.pyplot as plt

x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12, 9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

plt.scatter(x, y)
plt.show()


import matplotlib.pyplot as plt
from scipy import stats

x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12, 9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

slope, intercept, r, p, std_err = stats.linregress(x, y)

def myfunc(x):
    return slope * x + intercept

mymodel = list(map(myfunc, x))

plt.scatter(x, y)
plt.plot(x, mymodel)
plt.show()


import matplotlib.pyplot as plt
from scipy import stats

# Simple data
x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12, 9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

# Perform linear regression
slope, intercept, r, p, std_err = stats.linregress(x, y)

# Define the regression function
def myfunc(x):
    return slope * x + intercept

# Generate the model values
mymodel = list(map(myfunc, x))

# Scatter plot of data points
plt.scatter(x, y, color="blue", label="Data Points")

# Plot the regression line
plt.plot(x, mymodel, color="red", label=f"Regression Line (r={slope:.2f}, std_err={std_err:.2f})")

# Add labels and title
plt.legend()

# Display the plot
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression Plot")
plt.show()



from scipy import stats
x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12, 9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

slope, intercept, r, p, std_err = stats.linregress(x, y)

def myfunc(x):
    return slope * x + intercept

prediction = myfunc(10)

print(prediction)