# Task 1
"""
Write a function to read 'plenty.data' and plot it

The first column comtains the x values, all subsequent columns contain y values
"""

import numpy as np
import matplotlib.pyplot as plt

def read_data(data):
    """
    Reads data/plenty.data
    returns data as a 2D NumPy array of floats
    """
    with open(data, "r", encoding="ascii") as file:
        arr2d = []
        for line in file.readlines():
            split = line.split()
            arr1d = np.array(split, dtype=float)
            arr2d.append(arr1d)
    return np.array(arr2d)

def plot_data(data):
    """
    Plots data from the given 2D array using Matplotlib
    """
    plt.style.use('ggplot')
    for i in range(1,data[0].size): 
        xdata = data[:,0] # X values from the first column
        ydata = data[:,i] # Y values from subsequent columns
        plt.plot(xdata, ydata)
        
    # Plot is enhanced with labels and title
    plt.tick_params(axis='both', which='major', size=10, color='0')
    plt.ylabel("Y Coordinates",size=15)
    plt.xlabel("X Coordinates", size=15)
    plt.title("Plenty Data",fontweight='bold',size=20)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    twodarray = read_data('data/plenty.data')
    plot_data(twodarray)
 