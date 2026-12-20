# I developed and tested each section separately
# in code block in JupyterLab to understand the logic and check for errors.
# After testing each section, I combined them into a single code block
# to complete the IDW interpolation function.

# Example of input for original grid for the assignment
input_Grid = [[None, None, 20],
              [None, 3, 10],
              [25, 12, None]
             ]

# This function will calculate the distance between a missing cell and a known cell using distance formula.
# which i will use in my main IDW function as for loop to iterate every unknow and known value
def calculate_distance(point1, point2):
    dx = point1[0] - point2[0]
    dy = point1[1] - point2[1]
    distance = (dx ** 2 + dy ** 2) ** 0.5
    return distance

# This function also created to calculate weight using the power parameter 2 given in the assignment instruction. 
# This function i will use in the idw function as the for loop to iterate 

def calculate_weight(distance):
    weight = 1 / (distance ** 2)
    return weight

# IDW function
def idw(grid):
    # Check the dimension of the grid
    # a function can work with different sizes, not just 3*3.
    # So using len(), Python finds the dimensions.
    rows = len(grid)
    columns = len(grid[0])
    print(rows)
    print(columns)

   # The variable "known_points" is a empty list where i stored known value.
    known_points = []

    # Below for loop, a shows the row and b shows column
    # i am not using normal loops because it gives the cell values directly. 
    # However, the IDW needs the positions of the cells to calculate distances.
    # That is why i use range() and indices a and b. so, I use nested loops.
    # grid[a][b] are the value position, and the nested loops visit all nine cells

    for a in range(rows):
        for b in range(columns):
            if grid[a][b] is not None:  

    # As in IDW interpolation, every missing must be calculated from original known values. 
    # So, I need to store three information about each known cell such as Row position, Column position, and Numerical value
    # i am using append() for store
    # This will help the new interpolated values do not have influence on IDW calculations.
                known_points.append((a, b, grid[a][b]))

    # This output_grid variable is created for without changing the original grid store the output.
    output_grid = []

    # This nested loop visits each row separately to store the values of the current row and add the completed row to the output grid.
    # it means it copies the original grid into new grid so that we can modify the grid without losing original data.
    
    for row in grid:
        new_row = []
        for value in row:
            new_row.append(value)
        output_grid.append(new_row)

    # Now i need to distinguish Unknown values from known values. For this purpose, I combine nested loops with if else statements
    # This nested loops is for unknown value from the grid. This nested loop will made every calculation like distance and weight and find the
    # estimated value for the IDW unknown value.
    
    for a in range(rows):
        for b in range(columns):
            if grid[a][b] is None:
                unknown_point = (a, b)

                # I stores the sum of all weights and stores the sum of all weights multiplied by their known values.
                calculated_total_weight = 0
                total_weights = 0

                # Now, "for-loop" used to iterate over the calculated distance and weight from the previously declared funtion. 
                # However, i can obtain the known cell coordinates directly from this list "known_point" tuple
                
                for point in known_points:
                    distance = calculate_distance(unknown_point, point)
                    weight = calculate_weight(distance)

                    # Here known value multiplied by weight which is given in the assignment instruction
                    weighted_value = weight * point[2]

                    # Sum weighted value and weight to the total.
                    calculated_total_weight = calculated_total_weight + weighted_value
                    total_weights = total_weights + weight

                    # This line find the estimated value for the grid from weight
                estimated_value = calculated_total_weight / total_weights

                # This line is for putting the estimated value into the new grid
                output_grid[a][b] = estimated_value

    # Return the IWD new grid as output_grid which i declared previously
    return output_grid

# This line is going to call my IDW function
result = idw(input_Grid)

# I want to print the original grid
print("Original Grid:")

# i run this for loop to visits each row individually to find the input_Grid that contains the original data, including missing values.
# So the print displays the input current row.
for row in input_Grid:
    print(row)

# Idw grid
print("IDW Grid:")

# IDW function finds all the missing values estimates, and Original known values remain unchanged 
# and The original input grid was not modified.
# result contains the output final grid returned  from the idw function.
for row in result:
    print(row)
