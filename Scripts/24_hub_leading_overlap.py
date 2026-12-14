import pandas as pd

# Load both gene lists
hubs = pd.read_csv("Results/STRING/string_hub_genes.csv")
leading = pd.read_csv("Results/KEGG_GSEA/kegg_leading_genes.csv")

# Find common genes
leading = leading.drop_duplicates("Gene")
overlap = hubs.merge(leading, on="Gene", how="inner")

# Sort by network degree
overlap = overlap.sort_values("node_degree", ascending=False)

# Save results
overlap.to_csv(
    "Results/STRING/string_hub_leading_overlap.csv",
    index=False
)

print("\nCommon Hub and Leading-edge Genes:")
print(overlap.to_string(index=False))

print("\nTotal common genes:", len(overlap))