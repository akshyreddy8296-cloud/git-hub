import matplotlib.pyplot as plt
import numpy as np

# 1. Prepare data
# Generate 1000 evenly spaced points between 0 and 10
x = np.linspace(0, 10, 1000)
# Calculate the sine of each x value
y = np.sin(x)

# 2. Create the plot
plt.plot(x, y)

# 3. Customize the plot (optional, but recommended)
plt.title("A Simple Sine Curve")
plt.xlabel("X-axis Label")
plt.ylabel("Y-axis Label")
plt.grid(True) # Adds grid lines for better readability

# 4. Display the plot
plt.show()