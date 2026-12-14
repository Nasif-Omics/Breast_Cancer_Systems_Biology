import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

genes = ["GPX4", "ESRP1", "ESRRA", "GPX2", "EGFR",
         "ERN1", "ESR1", "ESRG", "ESR2", "BECN1"]

for gene in genes:
    c = control[control["Gene Name"] == gene].iloc[0, 1:]
    d = drug[drug["Gene Name"] == gene].iloc[0, 1:]

    result = pd.DataFrame({
        "Control": c.values,
        "Drug": d.values,
        "Difference": (d - c).values
    }, index=c.index)

    print("\n", gene)
    print(result.round(3))