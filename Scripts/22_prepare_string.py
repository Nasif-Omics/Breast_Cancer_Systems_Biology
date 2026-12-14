import pandas as pd

genes = pd.read_csv("Results/KEGG_GSEA/kegg_leading_genes.csv")["Gene"]
genes = genes.dropna().drop_duplicates()

genes.to_csv("Results/KEGG_GSEA/string_input.txt", index=False, header=False)

print("Total genes:", len(genes))
print("STRING input saved!")