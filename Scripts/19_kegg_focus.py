import pandas as pd

data = pd.read_csv("Results/KEGG_GSEA/kegg_results.csv")

terms = "CANCER|RAS SIGNALING|TNF SIGNALING|PI3K|JAK-STAT|MAPK|APOPTOSIS|P53|CELL CYCLE|ESTROGEN|STEROID HORMONE|FERROPTOSIS|RIBOSOME"

focus = data[data["Term"].str.contains(terms, case=False, na=False)]
focus = focus.sort_values("FDR q-val")

focus.to_csv("Results/KEGG_GSEA/focused_pathways.csv", index=False)

print(focus[["Term", "NES", "FDR q-val"]].to_string(index=False))

print("\nFocused pathways:", len(focus))
print("\nSaved successfully!")