import pandas as pd
from collections import Counter, defaultdict

data = pd.read_csv("Results/KEGG_GSEA/focused_pathways.csv")
data = data[data["FDR q-val"] < 0.05]

counts = Counter()
pathways = defaultdict(list)

for _, row in data.iterrows():
    for gene in str(row["Lead_genes"]).split(";"):
        if gene and gene != "nan":
            counts[gene] += 1
            pathways[gene].append(row["Term"])

result = pd.DataFrame([
    [gene, count, "; ".join(pathways[gene])]
    for gene, count in counts.most_common()
], columns=["Gene", "Pathway_Count", "Pathways"])

result.to_csv("Results/KEGG_GSEA/kegg_leading_genes.csv", index=False)

print("\nTop 20 recurring genes:")
print(result.head(20).to_string(index=False))

print("\nUnique genes:", len(result))
print("\nAnalysis completed!")