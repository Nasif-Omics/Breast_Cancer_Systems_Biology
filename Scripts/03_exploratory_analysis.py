import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

control["Group"] = "Control"
drug["Group"] = "Drug"

data = pd.concat([control, drug])

data = data.melt(
    id_vars=["Gene Name", "Group"],
    var_name="Cell Line",
    value_name="Expression"
)

print(data.groupby(["Cell Line", "Group"])["Expression"].agg(["mean", "median"]).round(3))

sns.boxplot(data=data, x="Cell Line", y="Expression", hue="Group", showfliers=False)

plt.title("Gene Expression: Control vs Drug")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("Results/expression_boxplot.png", dpi=300)
plt.show()