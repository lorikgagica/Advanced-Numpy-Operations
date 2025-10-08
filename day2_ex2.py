import numpy as np


# Generate and Filter a Radom Dataset
dataset = np.random.randint(1, 51, size=(5,5))
print("Original: \n", dataset)

# Filter values > 25 and replace with 0
dataset[dataset > 25] = 0
print("Modified Dataset: \n", dataset)


# Calculate summary stats
print("Sum: ", np.sum(dataset))
print("Mean: ", np.mean(dataset))
print("Standard Deviation: ", np.std(dataset))



# ADDITIONAL PRACTICE

# 1. Create a 3D random array and compute statistics along specific axes
# 2. Write a program to generate a dataset of random floats and normalize the values between 0 and 1
# 3. Implement conditional replacement to create a binary mask for values above a threshold
