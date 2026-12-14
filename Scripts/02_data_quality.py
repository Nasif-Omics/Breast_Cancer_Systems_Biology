import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

print("Missing values:")
print(control.isnull().sum().sum())
print(drug.isnull().sum().sum())

print("\nDuplicate genes:")
print(control["Gene Name"].duplicated().sum())
print(drug["Gene Name"].duplicated().sum())

print("\nSame genes:", control["Gene Name"].equals(drug["Gene Name"]))
print("Same columns:", list(control.columns) == list(drug.columns))