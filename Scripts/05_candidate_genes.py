import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

cells = control.columns[1:]

change = drug[cells] - control[cells]

down = change[(change < 0).all(axis=1)]

down.index = control.loc[down.index, "Gene Name"]

print("Genes decreased in all cell lines:")
print(down.round(3))

sns.heatmap(down, annot=True, fmt=".2f", cmap="RdBu_r", center=0)

plt.title("Consistently Downregulated Candidate Genes")
plt.xlabel("Breast Cancer Cell Lines")
plt.ylabel("Genes")
plt.tight_layout()

plt.savefig("Results/candidate_gene_heatmap.png", dpi=300)
plt.show()