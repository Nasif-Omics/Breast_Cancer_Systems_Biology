import pandas as pd

gsea = pd.read_csv("Results/Hallmark_GSEA_10000/results.csv")
genes = pd.read_csv("Results/paired_ttest_results.csv")

pathways = [
    "IL-6/JAK/STAT3 Signaling",
    "Epithelial Mesenchymal Transition",
    "TGF-beta Signaling",
    "Inflammatory Response",
    "Reactive Oxygen Species Pathway",
    "Apoptosis"
]

results = []

for pathway in pathways:
    row = gsea[gsea["Term"] == pathway].iloc[0]
    leading = row["Lead_genes"].split(";")

    selected = genes[genes["Gene"].isin(leading)].copy()
    selected["Pathway"] = pathway
    results.append(selected)

    print("\n", pathway)
    print("NES:", row["NES"], "| FDR:", row["FDR q-val"])
    print("Leading genes:", len(selected))
    print("Decreased:", (selected["Mean_Difference"] < 0).sum())
    print("Increased:", (selected["Mean_Difference"] > 0).sum())

pd.concat(results).to_csv(
    "Results/Hallmark_GSEA_10000/leading_edge_analysis.csv",
    index=False
)

print("\nAnalysis saved successfully!")