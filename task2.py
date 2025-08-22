# Task 2
"""
This code reads geographical data from a file and plots polygons representing
neighbourhoods in Edinburgh using OpenStreetMap tiles as a basemap.

When executed, data is read from 'natural_neighbourhoods.dat and displays
a plot with labeled neighbourhoods.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.lines as mlines
from shapely.geometry import Polygon
import cartopy
import cartopy.io.img_tiles

def read_data(filepath):
    """
    Reads a file from natural_neighbourhoods.data containing neighbourhood data
    and returns a dictionary containing neighbourhood names (keys)
    and their polygon coordinates (values)
    """
    with open(filepath, "r",  encoding="ascii") as file:
        neighbourhoods = {}

        for line in file.readlines():
            # Check if the line starts with an alphabet character for neighbourhood names
            if line[0].isalpha():
                currentneighbourhood = line.replace('\n','')
                datapoints = ''
            # Check for a blank line meaning the end of a neighbourhood's data
            elif line == '\n':
                datapoints = datapoints.replace(')','').replace('(','')\
                                        .replace(',','').replace('[','')\
                                        .replace(']','').replace('\n',' ')
                datapoints = datapoints.split()
                datapoints = [[float(datapoints[i]), float(datapoints[i+1])]
                            for i in range(0,len(datapoints),2)]
                # Create a Polygon onbject and att it to neighbourhoods dictionary
                neighbourhoods[currentneighbourhood] =  Polygon(datapoints)
            # Check if the data is numeric to add coordinate data
            elif line[2].isnumeric():
                datapoints += line

        if len(neighbourhoods) != 154:
            raise ValueError(f"Expected 154 neighbourhoods, but found {len(neighbourhoods)}.")
        else:
            print("Good job!")
    return neighbourhoods

def plotregion(neighbourhoods):
    """
    Plots the neighbourhood polygons on a map with OSM tiles as a basemap.
    """
    try:

        # Format the plot figure
        plt.figure(figsize=(10, 10), dpi=200)
        plt.subplots_adjust(left=0.1, right=0.6)

        # Define the coordinate reference system
        osgb = cartopy.crs.OSGB(approx=True)

        geo_axes = plt.axes(projection=osgb)

        # Calculate extent with polygons' coordinates
        x_min = float('inf')
        x_max = float('-inf')
        y_min = float('inf')
        y_max = float('-inf')

        for polygon in neighbourhoods.values():
            xcoord, ycoord = polygon.exterior.xy
            x_min = min(x_min, min(xcoord))
            x_max = max(x_max, max(xcoord))
            y_min = min(y_min, min(ycoord))
            y_max = max(y_max, max(ycoord))

        # Set the extent
        geo_axes.set_extent((x_min, x_max, y_min, y_max), crs=osgb)

        # Add OSM basemap tiles
        try:
            osm_tiles = cartopy.io.img_tiles.OSM()
            geo_axes.add_image(osm_tiles, 11)
        except Exception as e:
            print(f"Not so fast! Error loading OSM tiles: {e}")

        # Initialize a list for legend entries
        legend_entries = []
        index = 1

        # Loop over each neighbourhood and plot it
        for neighbourhood, polygon in neighbourhoods.items():
            # Generate a random RGB color for the polygon
            random_color = np.random.rand(3,)

            try:
                # Create a Cartopy feature from the polygon
                cartopy_feature = cartopy.feature.ShapelyFeature(
                    [polygon], osgb, edgecolor='grey', facecolor=random_color
                )
                geo_axes.add_feature(cartopy_feature, linewidth=0.8, alpha=0.8)

                # Calculate and plot the centroid with label
                center = polygon.centroid
                geo_axes.text(center.x, center.y, str(index), size=3, ha='center', va='center')

                # Create a legend entry for the current neighbourhood
                legend_entries.append(
                    mlines.Line2D([], [], linestyle='None', label=f"{index} = {neighbourhood}")
                )
                index += 1
            except Exception as e:
                print(f"Oops! Error plotting neighbourhood {neighbourhood}: {e}")

        # Add the legend to the plot
        geo_axes.legend(
            title='Legend', handles=legend_entries, loc='upper left', fontsize=3,
            ncol=3, bbox_to_anchor=(1.05, 1), borderaxespad=0.
        )
        plt.title('Edinburgh Neighborhoods with OSM Basemap')
        plt.show()
    except Exception as e:
        print(f"Try again... An unexpected error occurred setting up the plot: {e}")

if __name__ == "__main__":
    data = read_data('./data/natural_neighbourhoods.dat')
    plotregion(data)
