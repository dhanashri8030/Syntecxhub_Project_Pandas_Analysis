import pandas as pd

#STEP 1: Read the CSV file and create a DataFrame
df = pd.read_csv("student_data.csv")

# Display the original data
print("\nORIGINAL DATA")
print(df)

# Display the first 7 rows of the DataFrame
print("\nHEAD")
print(df.head(7))

# Display the last 5 rows of the DataFrame
print("\nTAIL")
print(df.tail(5))

# Display the data types of each column
print("\nDATA TYPES")
print(df.dtypes)

# STEP 2: SUMMARY STATISTICS of Marks & Attendance columns
# Calculate and display summary statistics for the 'Marks' column
print("\nSUMMARY STATISTICS of Marks")
print("Mean Marks:", df["Marks"].mean())
print("Median Marks:", df["Marks"].median())
print("Minimum Marks:", df["Marks"].min())
print("Maximum Marks:", df["Marks"].max())
print("Count:", df["Marks"].count())

# Calculate and display summary statistics for the 'Attendance' column
print("\nSUMMARY STATISTICS of Attendance")
print("Mean Attendance:", df["Attendance"].mean())
print("Median Attendance:", df["Attendance"].median())
print("Minimum Attendance:", df["Attendance"].min())
print("Maximum Attendance:", df["Attendance"].max())
print("Count:", df["Attendance"].count())

# STEP 3: FILTERING,SELECTING & SLICING THE DATA
# Filter and display students with marks less than 90
print("\nSTUDENTS WITH MARKS < 90")
filter = df[df["Marks"] < 90]
print(filter)
 
# Select and display specific columns: 'Name' and 'Certification'
print("\nSELECTED COLUMNS")
selected = df[["Name", "Certification"]]
print(selected)

# Display the 4 to 10 rows of the DataFrame
print("\n4 To 10 ROWS")
print(df[4:10])

# STEP 4: SAVE THE FILTERED DATA TO A NEW CSV FILE
# Save the filtered data to a new CSV file without the index
filter.to_csv("filtered_data.csv", index=False)
print("\nFiltered data saved successfully!")