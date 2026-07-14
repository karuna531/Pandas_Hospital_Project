import numpy as np
import pandas as pd

#read excel file
data = pd.read_excel("Data/Numpy_data.xlsx")
print(data.head())
print(data.info())
print("Shape of Data", data.shape)
print("Describe", data.describe())
print(data.tail())

#check missing and duplicated value
print(data.isnull().sum())
print("Duplicate_Data", data.duplicated().sum())

#clean data
#remove duplicate 
duplicate_removal = data.drop_duplicates(subset=["Emp_ID"],keep="first")
print(duplicate_removal.shape)
print(duplicate_removal.duplicated().sum())

# "fill null values after replacing infinite to null"
duplicate_removal.replace([np.inf, -np.inf], np.nan, inplace=True)

average_age = duplicate_removal["Age"].mean()
duplicate_removal["Age"]= duplicate_removal["Age"].fillna(average_age)

average_salary = duplicate_removal["Salary (NPR)"].median()
duplicate_removal["Salary (NPR)"]= duplicate_removal["Salary (NPR)"].fillna(average_salary)

missing_department =duplicate_removal["Department"].mode()[0]
duplicate_removal["Department"] = duplicate_removal["Department"].fillna(missing_department)

Experience_mean =duplicate_removal["Experience (Years)"].mean()
Experience_median = duplicate_removal["Experience (Years)"].median()
duplicate_removal["Experience (Years)"] = duplicate_removal["Experience (Years)"].fillna(Experience_median)

duplicate_removal["Performance Rating"]= duplicate_removal["Performance Rating"].fillna(duplicate_removal["Performance Rating"].median(), inplace=True)



# Replace negative salary
duplicate_removal["Salary (NPR)"] = np.where(duplicate_removal["Salary (NPR)"] < 0, duplicate_removal["Salary (NPR)"].mean(), duplicate_removal["Salary (NPR)"])


#deal with unrealistic value
print("Dealing with Unrealistic Value")
mean_salary = duplicate_removal["Salary (NPR)"].mean()
salary_std = duplicate_removal["Salary (NPR)"].std()
lower_bound = mean_salary - (3 * salary_std)
upper_bound = mean_salary + (3 * salary_std)
print(mean_salary, salary_std)

# Show unrealistic salary records
outliers = duplicate_removal[
    (duplicate_removal["Salary (NPR)"] < lower_bound) |
    (duplicate_removal["Salary (NPR)"] > upper_bound)
]

print("Number of Unrealistic Salary Records:", len(outliers))

# Remove rows with unrealistic salary
duplicate_removal = duplicate_removal[
    (duplicate_removal["Salary (NPR)"] >= lower_bound) &
    (duplicate_removal["Salary (NPR)"] <= upper_bound)
]
duplicate_removal.to_excel("Output/New_Numpy_clean_file.xlsx", index=False)

print("Cleaned file saved successfully.")