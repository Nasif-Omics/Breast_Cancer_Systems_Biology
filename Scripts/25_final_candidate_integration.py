import pandas as pd

candidates = pd.read_csv("Results/KEGG_GSEA/candidate_summary.csv")
hubs = pd.read_csv("Results/STRING/string_node_degrees_969_nodes.tsv", sep="\t")
kegg = pd.read_csv("Results/KEGG_GSEA/kegg_leading_genes.csv")

hubs = hubs.rename(columns={"#node": "Gene"})

result = candidates.merge(hubs[["Gene", "node_degree"]], on="Gene", how="left")
result = result.merge(kegg[["Gene", "Pathway_Count"]], on="Gene", how="left")

result = result.sort_values("node_degree", ascending=False, na_position="last")

result.to_csv("Results/Final_candidate_ranking.csv", index=False)

print(result.to_string(index=False))
print("\nFinal integration completed!")