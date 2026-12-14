import pandas as pd
from scipy.stats import ttest_rel
from statsmodels.stats.multitest import multipletests

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

cells = control.columns[1:]

test = ttest_rel(drug[cells], control[cells], axis=1)

result = pd.DataFrame({
    "Gene": control["Gene Name"],
    "Mean_Difference": (drug[cells] - control[cells]).mean(axis=1),
    "T_Statistic": test.statistic,
    "P_Value": test.pvalue
})

result["FDR"] = multipletests(result["P_Value"], method="fdr_bh")[1]

result = result.sort_values("P_Value")

result.to_csv("Results/paired_ttest_results.csv", index=False)

print("Top 15 genes:")
print(result.head(15).to_string(index=False))

print("\nP-value < 0.05:", (result["P_Value"] < 0.05).sum())
print("FDR < 0.05:", (result["FDR"] < 0.05).sum())