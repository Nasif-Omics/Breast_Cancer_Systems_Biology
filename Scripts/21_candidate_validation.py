import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx").set_index("Gene Name")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx").set_index("Gene Name")

genes = ["AKT2", "CLSTN1", "PIK3CA", "AKT1", "RNASE3",
         "PIK3R1", "PIK3R2", "EGFR", "TP53", "NRAS",
         "ESR1", "GPX4"]

rows = []

for gene in genes:
    for cell in control.columns:
        c = control.loc[gene, cell]
        d = drug.loc[gene, cell]
        rows.append([gene, cell, c, d, d-c])

result = pd.DataFrame(rows, columns=["Gene", "Cell_Line", "Control", "Drug", "Difference"])

result.to_csv("Results/KEGG_GSEA/candidate_expression.csv", index=False)

summary = result.groupby("Gene").agg(
    Mean_Difference=("Difference", "mean"),
    Increased=("Difference", lambda x: (x > 0).sum()),
    Decreased=("Difference", lambda x: (x < 0).sum())
)

summary.to_csv("Results/KEGG_GSEA/candidate_summary.csv")

print("\nCandidate gene validation:")
print(summary.round(4).to_string())

print("\nValidation completed!")