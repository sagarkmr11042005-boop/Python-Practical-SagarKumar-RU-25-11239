# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 4
# Question Number: 4.3

import numpy as np


# Create 120 numerical values
data = np.arange(1, 121, dtype=float)

# Insert missing values
data[5] = np.nan
data[25] = np.nan
data[70] = np.nan

# Insert some outliers
data[10] = 500
data[50] = 600


# Convert into 2D array (30 rows, 4 columns)
matrix = data.reshape(30, 4)

print("===== ORIGINAL 2D ARRAY =====")
print(matrix)


# Create masked array
masked_data = np.ma.masked_invalid(matrix)

# Calculate median of each column
column_medians = np.ma.median(masked_data, axis=0)

print("\nColumn Medians:")
print(column_medians)


# Replace missing values using column medians
clean_matrix = masked_data.filled(0)

for i in range(clean_matrix.shape[0]):

    for j in range(clean_matrix.shape[1]):

        if masked_data.mask[i, j]:
            clean_matrix[i, j] = column_medians[j]


print("\n===== CLEANED MATRIX =====")
print(clean_matrix)


# Calculate statistical values
print("\n===== STATISTICAL ANALYSIS =====")

print("Mean:", np.mean(clean_matrix, axis=0))

print("Median:", np.median(clean_matrix, axis=0))

print("Standard Deviation:", np.std(clean_matrix, axis=0))

print("Minimum:", np.min(clean_matrix, axis=0))

print("Maximum:", np.max(clean_matrix, axis=0))


# Array slicing
print("\n===== ARRAY SLICING =====")

print("First 5 Rows:")
print(clean_matrix[:5, :])

print("\nFirst Column:")
print(clean_matrix[:, 0])

print("\nFirst 10 Values:")
print(clean_matrix[:10, :])


# Reshape into 3D array
three_d_array = clean_matrix.reshape(3, 10, 4)

print("\n===== 3D ARRAY =====")
print(three_d_array)

print("\n3D Array Shape:", three_d_array.shape)


# Broadcasting operation
print("\n===== BROADCASTING =====")

adjustment = np.array([10, 20, 30, 40])

adjusted_matrix = clean_matrix + adjustment

print("Adjustment Values:", adjustment)

print("Adjusted Matrix:")
print(adjusted_matrix)


# Outlier detection using IQR
print("\n===== OUTLIER DETECTION =====")

Q1 = np.percentile(clean_matrix, 25, axis=0)

Q3 = np.percentile(clean_matrix, 75, axis=0)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR

upper_limit = Q3 + 1.5 * IQR

outliers = (
    (clean_matrix < lower_limit) |
    (clean_matrix > upper_limit)
)

print("Outlier Values:")
print(clean_matrix[outliers])


# Final summary
print("\n===== FINAL SUMMARY =====")

print("Total Elements:", clean_matrix.size)

print("Number of Rows:", clean_matrix.shape[0])

print("Number of Columns:", clean_matrix.shape[1])

print("Missing Values Replaced:", np.sum(masked_data.mask))

print("Analysis Completed Successfully!")