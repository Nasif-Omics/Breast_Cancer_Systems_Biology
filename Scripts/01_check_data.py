import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

print("Control data:", control.shape)
print("Drug data:", drug.shape)

print("\nControl preview:")
print(control.head())

print("\nDrug preview:")
print(drug.head())