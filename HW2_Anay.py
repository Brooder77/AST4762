#Anay Amalean - HW2 - 9/3/2025

import numpy as np
import matplotlib.pyplot as plt

#2a1

x = np.arange(0, 1001)
print("Number of elements is", x.size)

#2a2
print("Datatype", x.dtype)
print("Min", x.min())
print("Max", x.max())

#2b1
x = (x / 1000) * (2 * np.pi)

#2b2
print("New Min", x.min())
print("New Max", x.max())

#2c
y = np.sin(x)

#2d
print("Element at index 234", y[234])

#3a

# Plot
plt.figure()   
plt.plot(x, y, label="sin(x)")

# Axis Labels
plt.xlabel("x (radians)")
plt.ylabel("y (sin(x))")
plt.title("Sine function from 0 to 2π")
plt.legend()


#3b

plt.savefig("sine_plot.png")

#4a

#Creates intervals and clips at pm 0.5
r = np.linspace(-1,1, 101)
rclipped = np.clip(r, -0.5, 0.5)

#Creates separate graph
plt.figure()
plt.plot(r, r, label="OG ramp")        
plt.plot(r, rclipped, label="Clipped ramp") 

#Axis labels
plt.xlabel("r")
plt.ylabel("Value")
plt.title("Original and Clipped Ramp")
plt.legend()

#4b
plt.savefig("Clipped_plot.pdf")

plt.show()


"""Astropy and Astroquery

Astropy can handle coordinate systems such as celestial coordinates, units specific to astronomy, and specific dates and times of day.
It also works with specific formats such as FITS, and can create tables and has specific constants ready to use. Great for plotting data.

Astroquery, unsurprisingly, queries astronomical databases. 
This essentially means that people can have a large amount of data to use for personal projects or other. 
It is great for astronomical data analysis and makes the process much easier.

"""