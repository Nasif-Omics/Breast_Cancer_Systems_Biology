import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Results/Final_candidate_ranking.csv")
df = df.sort_values("node_degree")

y = range(len(df))
fig, ax = plt.subplots(1, 3, figsize=(17, 7))

# Expression direction
ax[0].barh([i - 0.18 for i in y], df["Increased"],
           height=0.35, label="Increased")
ax[0].barh([i + 0.18 for i in y], df["Decreased"],
           height=0.35, label="Decreased")
ax[0].set_title("Expression Direction")
ax[0].set_xlabel("Cell lines")
ax[0].legend()

# STRING network
ax[1].barh(y, df["node_degree"])
ax[1].set_title("STRING Network Degree")
ax[1].set_xlabel("Interactions")

# KEGG pathways
ax[2].barh(y, df["Pathway_Count"])
ax[2].set_title("KEGG Pathway Count")
ax[2].set_xlabel("Pathways")

for a in ax:
    a.set_yticks(list(y))
    a.set_yticklabels(df["Gene"])

plt.tight_layout()
plt.savefig("Results/final_candidate_evidence.png", dpi=300)
print("Final figure saved!")