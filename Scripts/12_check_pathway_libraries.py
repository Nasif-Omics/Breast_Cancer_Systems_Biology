import pandas as pd
import gseapy as gp

genes = pd.read_csv(
    "Results/gsea_ranked_genes.rnk",
    sep="\t",
    header=None
)

print("Total genes:", len(genes))
print("Duplicate genes:", genes[0].duplicated().sum())
print("Tied scores:", genes[1].duplicated().sum())

libraries = gp.get_library_name(organism="Human")

for word in ["Hallmark", "GO_Biological_Process", "KEGG"]:
    found = [x for x in libraries if word.lower() in x.lower()]
    print("\n", word)
    print(found[:10])