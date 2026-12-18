**IDW Interpolation:**

This Python program finds missing numbers in a grid. A missing number is shown as None. I use a method called IDW to find these numbers. 
A number in a nearby cell has more effect than a number far away as Tobler’s First Law of Geography.

**How the code works**
1. Count the rows and columns. although it is not necessary, before start it should know about the dimension of the grid then, i save all known numbers and their positions.
2. Make a new copy of the grid and Find the missing cells.
3. I calculate the distance and weight using those functions, then use in the main iwd function.
4. I define a function idw(grid) to Fills in the missing numbers and returns a new grid.
8. Print the original and new grids.
   
**So far, I used 3 functions**
1. calculate_distance() which Finds the distance between two cells.
2. calculate_weight() which Finds the weight from the distance.
3. function idw(grid) main task to fill in the missing numbers and return a new grid.
