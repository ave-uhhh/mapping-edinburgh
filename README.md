Python Programming 
===================

Task 1
Plotting Data
------
This code reads and plots data from the file [plenty.data](data/plenty.data). 
The first column of the file contain x values and subsequent columns contain y values.

The datafile [plenty.data](data/plenty.data) should be stored in a ./data/ directory.

Running [task1.py](task1.py) will read and display a plot of the data.

Requirements:
Python3.x
Numpy
Matplotlib

Task 2
Plotting Neighbourhood Polygons
------
This code reads geographical data stored in the [natural_neighbourhoods.dat](data/natural_neighbourhoods.dat) file and
plots polgons on a map showing the neighbourhoods of Edinburgh with OpenStreenMap tiles as a basemap.

The file is expected to have a specific format where each neighbourhood name is followed by lines of coordinate data that form the vertices of a polygon. 
Blank lines separate different neighbourhoods.

[task2.py](task2.py) contains the script to read data and plot neighbourhoods.
154 Neghbourhoods are labeled with indecies for clarity.
To run [task2.py](task2.py), ensure that the [natural_neighbourhoods.dat](data/natural_neighbourhoods.dat) file is in a ./data/ directory.

A potential exception is raised in the first function. It is known from the assignment README.md
the number of neighbourhoods must be 154, so this is verified with an if else statement.
Three try-except blocks were added to the code in areas that are prone to errors (accessing file data, handling projections, and plotting).

Requirements:
Python3.x
Numpy
Matplotlib
Shapely
Cartopy

---------
