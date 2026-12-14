import pandas as pd

files = {
    "Control": "Input_Data/Transciptomic-Data--Control-Group.xlsx",
    "Drug": "Input_Data/Transciptomic-Data--Drug-Group.xlsx"
}

for group, file in files.items():
    data = pd.read_excel(file)
    values = data.iloc[:, 1:]

    print("\n", group)
    print("Minimum:", values.min().min())
    print("Maximum:", values.max().max())
    print("Median:", values.stack().median())

    print("\nValues near 1.0:")
    print((values <= 1.01).sum())