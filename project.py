import pandas as pd
df = pd.read_excel('Data/Baisakh.xlsx')
# print(df.head())
# print (df.describe())
# print(df.info())
# print(df.columns)
# print(df.shape)
dd= pd.DataFrame(df)
# print(dd.tail())
print (dd["Name"], [dd["Age"]])

baisakh = pd.read_excel('Data/Baisakh.xlsx')
jestha = pd.read_excel('Data/Jestha.xlsx')
ashar = pd.read_excel('Data/Asar.xlsx')
baisakh["Month"] = "baisakh"
jestha["Month"] = "jestha"
ashar["Month"] = "ashar"
combined_data = pd.concat([baisakh, jestha, ashar], ignore_index=True)
print(combined_data.head())
print(combined_data.tail())
# TO find the number of  rows and column
# print(combined_data.shape)
combined_data.to_excel('Data/combined_data.xlsx', index=False)
print(combined_data.shape)
print(combined_data.isnull().sum()) 
print("duplicate values in the data:")
print(combined_data["PatientID"].duplicated().sum())
combined_data_duplicate_removal = combined_data.drop_duplicates(subset=["PatientID"], keep="first")
print(combined_data_duplicate_removal.shape)
print("Null values in the data after removing duplicates:")
print(combined_data_duplicate_removal.isnull().sum())
avg_age = combined_data_duplicate_removal["Age"].mean()
print("Average age of patients:", avg_age)
combined_data_duplicate_removal["Age"]= combined_data_duplicate_removal["Age"].fillna(avg_age)
print(combined_data_duplicate_removal.isnull().sum())
combined_data_duplicate_removal["Bill"] = combined_data_duplicate_removal["Bill"].fillna(0)
print(combined_data_duplicate_removal.isnull().sum())
age_distribution = combined_data_duplicate_removal.query("Age > 50")
print("Patients above 50 years of age:", age_distribution.shape)
department_distribution = combined_data_duplicate_removal.query("Department == 'Surgery'")
print(department_distribution.shape[0])
bill_greater_than_1000 = combined_data_duplicate_removal.query("Bill > 10000")
print("Bill Greater than 1000:", bill_greater_than_1000.shape[0])
name_starts_with_R = combined_data_duplicate_removal.query("Name.str.startswith('R')")
print("Names starting with 'R':", name_starts_with_R.shape[0])
age_greater_than_50_and_surgery_dept = combined_data_duplicate_removal.query("Age > 50 and Department == 'Surgery'")
print("Patients above 50 years of age and in Surgery department:", age_greater_than_50_and_surgery_dept.shape[0])
age_smaller_than_18_bill_less_than_1500 = combined_data_duplicate_removal.query("Age < 18 or Bill < 1500")
print("Patients below 18 years of age or with Bill less than 1500:", age_smaller_than_18_bill_less_than_1500.shape[0])
highest_bill = combined_data_duplicate_removal["Bill"].max()
print("Highest Bill:", highest_bill)
lowest_bill = combined_data_duplicate_removal["Bill"].min()
print("Lowest Bill:", lowest_bill)
oldest_patient = combined_data_duplicate_removal["Age"].max()
print("Oldest Patient Age:", oldest_patient)
highest_bill = combined_data_duplicate_removal.sort_values(by="Bill", ascending=False)
print("Patient with highest bill:", highest_bill.head())
youngest_patient = combined_data_duplicate_removal.sort_values(by="Age", ascending=True)
print("Patient with youngest age:", youngest_patient.head())
combined_data_duplicate_removal["Discount"]= combined_data_duplicate_removal["Bill"] *0.05
combined_data_duplicate_removal["Tax"]= combined_data_duplicate_removal["Bill"] *0.13
combined_data_duplicate_removal["Total_Bill"]= combined_data_duplicate_removal["Bill"] + combined_data_duplicate_removal["Tax"] - combined_data_duplicate_removal["Discount"]
print(combined_data_duplicate_removal.head())
combined_data_duplicate_removal["bill_category"] = combined_data_duplicate_removal["Bill"].apply(lambda x: 'Low' if x < 5000 else "Medium" if x < 10000 else "High")
print(combined_data_duplicate_removal["bill_category"].head())
doctor = pd.read_excel('Data/Doctors.xlsx')
print(doctor.head())
print(doctor.describe())
print(doctor.info())
merged_data = pd.merge(combined_data_duplicate_removal, doctor, on="DoctorID", how="inner")
merged_data.to_excel('Data/merged_data.xlsx', index=False)
print(merged_data.head())
avg_bill_per_doctor = merged_data.groupby("DoctorName")["Bill"].mean()
print(avg_bill_per_doctor)
avg_bill_per_department = merged_data.groupby("Department")["Bill"].mean()
print(avg_bill_per_department)
highest_bill_by_doctor = merged_data.groupby("DoctorName")["Bill"].max()
print("highest bill:", highest_bill_by_doctor)
pivot = pd.pivot_table(  merged_data,  index="Department", columns="Month",  values="Bill", aggfunc="sum") 
print(pivot.head())

##✔ Which department earned the highest revenue?
h_revenue =  merged_data.groupby("Department")["Bill"].sum()
print("Highest revenue department:", h_revenue)
max_dept =h_revenue.idxmax()
max_revenue = h_revenue.max()
print("Department with highest revenue:", max_dept, max_revenue )

## Which doctor treated the most patients?
most_patient_dr = merged_data.groupby("DoctorName")["PatientID"].count()
print("Doctor treated the most patients:", most_patient_dr)
max_dr = most_patient_dr.idxmax()
max_patient_count = most_patient_dr.max()
print("Doctor with most patients:", max_patient_count, max_dr)

##Average patient age by department?
avg_patient = merged_data.groupby("Department")["Age"].mean()
avg_patient_dept = avg_patient.idxmax()
avg_patient_age = avg_patient.max()
print("Average patient age by department:", avg_patient_dept, avg_patient_age)

## Which month had the highest revenue?
h_rev = merged_data.groupby("Month")["Bill"].sum()
h_rev_month = h_rev.idxmax()
h_rev_amount = h_rev.max()
print("Month with highest revenue:", h_rev_month, h_rev_amount)

# Top 10 highest bills?
top_10_highest_bills = merged_data.groupby("PatientID")["Bill"].sum().nlargest(10)
print("Top 10 highest bills:", top_10_highest_bills)


# Lowest revenue department?
low_rev_department = merged_data.groupby("Department")["Bill"].sum().idxmin()
low_rev_amount = merged_data.groupby("Department")["Bill"].sum().min()
print("Department with lowest revenue:", low_rev_department, low_rev_amount)

#  How many male/female patients?
m_f_count = merged_data.groupby("Gender").size()
print("Number of male patients:", m_f_count)

# Revenue by gender?
rev_by_gender = merged_data.groupby("Gender")["Bill"].sum()
print("Revenue by gender:", rev_by_gender)


# Average bill by month?
avg_bill_by_month = merged_data.groupby("Month")["Bill"].mean()
print("Average bill by month:", avg_bill_by_month)

# Top10Patients.xlsx -Step 1: Find the top 10 patients with the highest total bills 
# Converting Series  into a DataFrame and renaming it
top_10_patients = top_10_highest_bills.reset_index()
top_10_patients.columns = ["PatientID", "Total_Bill"]
top_10_patients.to_excel("Output/Top10Patients.xlsx", index=False)


# RevenueReport.xlsx
revenue_report = h_rev.reset_index()
revenue_report.columns = ["Month", "Total_Revenue"]
revenue_report.to_excel("Output/RevenueReport.xlsx", index=False)

# DepartmentReport.xlsx
department_report = merged_data.groupby("Department").agg(
    Total_Patients=("PatientID", "count"),
    Total_Revenue=("Bill", "sum"),
    Average_Age=("Age", "mean"),
    Male=("Gender", lambda x: (x == "Male").sum()),
    Female=("Gender", lambda x: (x == "Female").sum())
).reset_index()
department_report.columns = ["Department", "Total_Patients", "Total_Revenue", "Average_Age", "Male", "Female"]   
department_report.to_excel("Output/DepartmentReport.xlsx", index=False)

#doctor Report.xlsx
doctor_report = merged_data.groupby("DoctorName").agg(
    TotalPatients=("PatientID","count"),
    Revenue=("Bill","sum"),
    AverageBill=("Bill","mean")
)
doctor_report = doctor_report.reset_index()
doctor_report.to_excel("Output/DoctorReport.xlsx", index=False)
