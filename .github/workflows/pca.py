import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

#STEP1:LOAD THE DATASET

print("DATA VALIDATION ANA DIMENSIONALITY REDUCTION")
print("_"*50)

file_path = "input_data.csv"

try:
  df=pd.read_csv(file_path)
  print("\nDataset loaded successfully!")

exceptFileNotFoundError:

print("\nError: Dataset file not found!")
print("Please place input_data.csv in the project folder.")
raise SystemExit

#STEP2:DISPLY DATASET INFORMATION

print("\nOriginalDataset:")
print(df.head())

print("\nDataset shape:",df.shape)

print("\nColumn Data Types:")
print(df.dtypes)

#SETP3:DATA VALIDATION

print("\nDATA VALIDATION")
print("_"*50)

#Check duplicate column names
if not df.columns.is_unique:
  raise ValueError("Duplicate column names datected!")

#Check whether all column are numerical
