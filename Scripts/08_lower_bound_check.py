import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

cells = control.columns[1:]

for cell in cells:
    data = pd.DataFrame({
        "Gene": control["Gene Name"],
        "Control": control[cell],
        "Drug": drug[cell]
    })

    low = data[data["Drug"] <= 1.01]

    print("\n", cell)
    print(low.to_string(index=False))