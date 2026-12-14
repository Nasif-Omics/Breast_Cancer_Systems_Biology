import gseapy as gp

result = gp.prerank(
    rnk="Results/gsea_ranked_genes.rnk",
    gene_sets="GO_Biological_Process_2026",
    permutation_num=10000,
    min_size=15,
    max_size=500,
    seed=42,
    outdir="Results/GO_GSEA_10000"
)

data = result.res2d.sort_values("FDR q-val")

data.to_csv("Results/GO_GSEA_10000/go_results.csv", index=False)

print("\nTop 15 GO pathways:")
print(data[["Term", "NES", "NOM p-val", "FDR q-val"]].head(15).to_string(index=False))

print("\nFDR < 0.05:", (data["FDR q-val"] < 0.05).sum())

print("\nRefined GO analysis completed!")