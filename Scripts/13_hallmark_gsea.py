import gseapy as gp
import pandas as pd
import os

os.makedirs("Results/Hallmark_GSEA", exist_ok=True)

result = gp.prerank(
    rnk="Results/gsea_ranked_genes.rnk",
    gene_sets="MSigDB_Hallmark_2020",
    permutation_num=1000,
    min_size=15,
    max_size=500,
    seed=42,
    outdir="Results/Hallmark_GSEA"
)

data = result.res2d

data.to_csv(
    "Results/Hallmark_GSEA/hallmark_results.csv",
    index=False
)

print("\nTop enriched pathways:")

print(data[
    ["Term", "NES", "NOM p-val", "FDR q-val"]
].head(15).to_string(index=False))

print("\nGSEA analysis completed!")