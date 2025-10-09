import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D']
values = [10, 15, 7, 12]

plt.bar(categories, values, color='green')  # bar chart
plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()





line plot

import matplotlib.pyplot as plt 

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y, color='blue')  # line plot
plt.title("Line Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()

scatterplot

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [5, 7, 4, 9, 1]

plt.scatter(x, y, color='red')  # scatter plot
plt.title("Scatter Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()


subplot with multiple plots in one figure


import matplotlib.pyplot as plt

x = [1, 2, 3, 4]

# Create a 1 row, 2 column subplot
fig, axs = plt.subplots(1, 2)

# First subplot: Line plot
axs[0].plot(x, [i**2 for i in x], color='purple')
axs[0].set_title("Line Plot")

# Second subplot: Bar chart
axs[1].bar(['A', 'B', 'C', 'D'], [3, 7, 2, 5], color='orange')
axs[1].set_title("Bar Chart")

plt.tight_layout()  # avoids overlap
plt.show()





