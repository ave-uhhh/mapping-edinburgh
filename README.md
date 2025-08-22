Python Programming Assignment
=============================

You will end up writing new files. Remember that you need to add new files to Git before you can commit them using 
```
git add some_file.py
git commit -m "Your description of the changes"
git push
```
For both tasks you should consider the file and directory structure of your code. All submitted files should be .py files, __NOT__ Jupyter Notebooks. 

 ---------

Task 1
------
 1. Write a function that reads the data set [plenty.data](data/plenty.data)
 2. The data should be converted to float
 3. Handle any number of columns
 4. Plot all data using Matplotlib and enhance your plot to display your skills with this plotting library.
 5. Comment your code

__Note__ 
[plenty.data](data/plenty.data) is a space separated text file with no header. 
The first column contains *x* coordinates and all subsequent columns contain corresponding series of *y* coordinates. 
You should plot the x coordinate column against all y coordinate columns.

 ---------
 
Task 2
------
Produce a plot of the Natural Neighbouhood polygon data stored in the [natural_neighbourhoods.dat](data/natural_neighbourhoods.dat) file. These data are projected using the [OSGB 1936/British National Grid](https://spatialreference.org/ref/epsg/osgb-1936-british-national-grid/) projection. These data can be found on the [City of Edinburgh Council Mapping Portral](http://data.edinburghcouncilmaps.info) and are licensed under the [Open Government License v3.0](http://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

* Your code should be reusable and demonstrate all that you have learnt.
* The data file is relatively complex; you will need to identify the different types of line in the file, and then process the information on each line accordingly.
* You should consider what data structures are most appropriate to store these data (perhaps a dictionary?).
* You might also investigate the [Cartopy](https://scitools.org.uk/cartopy/docs/latest/) package which will allow you to produce a nice map and display your ability to read and understand documentation. 

 __Note__ To mirror real world data, you will find that there are oddities in this dataset which you will have to handle.


 ---------

 Deadlines
 ---------
  * **Intermediate deadline — 1400 Thursday Week 5**
  
    Please attempt **Task 1** before this time. We'll hold an informal code review of Task 1 in groups during a tutorial. The assignment is not assessed at this stage and may be revised afterwards.

  * **Final submission - both Task 1 and 2 due 1400 Thursday Week 8**
  
    1. Push the changes to your GitHub repository
    2. *Tag* a *release* in GitHub web (see below). 
    3. Submit a zip archive of your work to Learn (you can generate this from GitHub - see below, but you should take care to anonymise your work).
  
 ---------

## To tag and release your code in Github

### To create an initial release in GitHub and download your code as a zip archive:

1. Ensure all your code is tested. pushed to GitHub and visible in the web interface.
2. In GitHub web interface, when viewing the root of your repository you should see "0 tags" at the top. Click on this.
3. Press the "Create a new release" button
4. Select "Choose a tag" > Enter a new tag (e.g. "v0.1") > "Create new tag"
5. Enter a Release title (e.g "Final submission")
6. Describe the release (optional)
7. Press the "Publish release" button.
8. Under "Assets" for this release you should see a link to download "Source code (zip)". Download this. The zip filename contains your student number, as does the directory inside it.
9. To anonymise the code, extract the zip file, rename the inner directory, and create a new zip archive. 
  

### To create an subsequent release in GitHub 

This is similar to the initial release:
1. In the root of your repository Click on "tags"
2. Select "Releases" > then "Draft a new release"
3. Continue as above. 
