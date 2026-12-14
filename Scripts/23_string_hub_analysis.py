import pandas as pd

# Load network data
degrees = pd.read_csv(
    "Results/STRING/string_node_degrees_969_nodes.tsv",
    sep="\t"
)

# Find top 20 hub proteins
degrees = degrees.rename(columns={"#node": "Gene"})
top20 = degrees.sort_values("node_degree", ascending=False).head(20)

top20.to_csv("Results/STRING/string_hub_genes.csv", index=False)

# Extract interactions of hub proteins
edges = pd.read_csv(
    "Results/STRING/string_interactions_short_969_nodes.tsv",
    sep="\t"
)

hub_genes = top20["Gene"]

hub_edges = edges[
    edges["#node1"].isin(hub_genes) |
    edges["node2"].isin(hub_genes)
]

hub_edges.to_csv("Results/STRING/string_hub_interactions.csv", index=False)

print("\nTop 20 Hub Proteins:")
print(top20[["Gene", "node_degree"]].to_string(index=False))

print("\nHub analysis completed!")
print("Hub interactions:", len(hub_edges))