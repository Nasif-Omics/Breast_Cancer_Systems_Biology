import gseapy as gp

result = gp.prerank(
    rnk="Results/gsea_ranked_genes.rnk",
    gene_sets="MSigDB_Hallmark_2020",
    permutation_num=10000,
    min_size=15,
    max_size=500,
    seed=42,
    outdir="Results/Hallmark_GSEA_10000"
)

data = result.res2d
data.to_csv("Results/Hallmark_GSEA_10000/results.csv", index=False)

columns = ["Term", "NES", "NOM p-val", "FDR q-val", "Lead_genes"]

print("\nSignificant pathways:")
print(data[data["FDR q-val"] < 0.05][columns].to_string(index=False))

print("\nSTAT3 pathway:")
print(data[data["Term"].str.contains("IL-6/JAK/STAT3", na=False)][columns].to_string(index=False))

print("\nRefined GSEA completed!")