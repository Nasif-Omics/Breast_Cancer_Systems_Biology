import pandas as pd

data = pd.read_csv("Results/paired_ttest_results.csv")

data = data[["Gene", "T_Statistic"]].dropna()

data = data.sort_values("T_Statistic", ascending=False)

data = data.drop_duplicates("Gene")

data.to_csv(
    "Results/gsea_ranked_genes.rnk",
    sep="\t",
    index=False,
    header=False
)

print("Total ranked genes:", len(data))

print("\nTop 10 genes:")
print(data.head(10))

print("\nBottom 10 genes:")
print(data.tail(10))

print("\nGSEA ranking file saved!")