# Create numpy array np_height_in that is equal to first column of np_baseball.
# Print out the mean of np_height_in.
# Print out the median of np_height_in

import numpy as np
import pandas as pd
np_baseball = np.array(pd.read_csv("https://assets.datacamp.com/course/intro_to_python/baseball.csv")[['Height', 'Weight', 'Age']])

# Create np_height_in from np_baseball
np_height_in = np_baseball[:,0]
print(np_height_in)

# Print out the mean of np_height_in
print(np.mean(np_height_in))


# Print out the median of np_height_in
print(np.median(np_height_in))

