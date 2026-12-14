import pandas as pd
import matplotlib.pyplot as plt

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

cells = control.columns[1:]

change = drug[cells] - control[cells]

result = pd.DataFrame({
    "Gene": control["Gene Name"],
    "Mean_Difference": change.mean(axis=1),
    "Median_Difference": change.median(axis=1),
    "Decreased": (change < 0).sum(axis=1),
    "Increased": (change > 0).sum(axis=1)
})

result = result.sort_values("Mean_Difference")

result.to_csv("Results/gene_ranked_list.csv", index=False)

print("Total genes:", len(result))

print("\nTop 15 decreased genes:")
print(result.head(15).to_string(index=False))

print("\nTop 15 increased genes:")
print(result.tail(15).iloc[::-1].to_string(index=False))

plt.hist(result["Mean_Difference"], bins=50)
plt.title("Distribution of Gene Expression Differences")
plt.xlabel("Mean Drug - Control Difference")
plt.ylabel("Number of Genes")
plt.tight_layout()

plt.savefig("Results/gene_difference_distribution.png", dpi=300)
plt.show()

print("\nGene ranking saved successfully!")