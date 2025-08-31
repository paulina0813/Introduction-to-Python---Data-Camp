# The code to print out the mean height is already included. Complete the code for the median height.
# Use np.std() on the first column of np_baseball to calculate stddev.
# Do big players tend to be heavier? Use np.corrcoef() to store the correlation between the first and second column of np_baseball in corr.


import numpy as np
import pandas as pd
np_baseball = np.array(pd.read_csv("https://assets.datacamp.com/course/intro_to_python/baseball.csv")[['Height', 'Weight', 'Age']])


avg = np.mean(np_baseball[:,0])
print("Average: " + str(avg))

# Print median height
med = np.median(np_baseball[:,0])
print("Median: " + str(med))

# Print out the standard deviation on height
stddev = np.std(np_baseball[:,0])
print("Standard Deviation: " + str(stddev))

# Print out correlation between first and second column
corr = np.corrcoef(np_baseball[:,0], np_baseball[:,1])
print("Correlation: " + str(corr))
