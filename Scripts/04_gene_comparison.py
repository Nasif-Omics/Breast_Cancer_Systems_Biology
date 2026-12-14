import pandas as pd

control = pd.read_excel("Input_Data/Transciptomic-Data--Control-Group.xlsx")
drug = pd.read_excel("Input_Data/Transciptomic-Data--Drug-Group.xlsx")

cells = control.columns[1:]

diff = drug[cells] - control[cells]

diff.insert(0, "Gene Name", control["Gene Name"])

diff["Mean Difference"] = diff[cells].mean(axis=1)
diff["Increased"] = (diff[cells] > 0).sum(axis=1)
diff["Decreased"] = (diff[cells] < 0).sum(axis=1)

print("Most increased genes:")
print(diff.nlargest(10, "Mean Difference"))

print("\nMost decreased genes:")
print(diff.nsmallest(10, "Mean Difference"))

print("\nIncreased in all five cell lines:",
      (diff["Increased"] == 5).sum())

print("Decreased in all five cell lines:",
      (diff["Decreased"] == 5).sum())

diff.to_csv("Results/gene_expression_differences.csv", index=False)

print("\nResults saved successfully!")