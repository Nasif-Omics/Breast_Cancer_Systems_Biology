# Project 2 — PDC-100 Response in Breast Cancer Cell Lines

This project compares gene expression in five breast cancer cell lines
treated with PDC-100 or vehicle for 48 hours. I looked for genes that
changed consistently, pathways that might explain the response, and
evidence relevant to combining PDC-100 with a STAT3 inhibitor.

## What I found

- Ten genes decreased in all five cell lines. None passed the gene-level
  FDR threshold of 0.05.
- The reactive oxygen species pathway met the enrichment cutoff under both
  rankings checked. The IL-6/JAK/STAT3 result depended on the ranking method.
- The available data were insufficient to determine whether adding a
  STAT3 inhibitor would improve the response to PDC-100.

## Data Source

- The gene expression datasets used in this project were obtained from a publicly available research database.

## Project files

- [Report.docx](Report.docx) answers the three research questions.
- `Input_Data/` contains the original control and treatment Excel files.
- `Scripts/` contains the numbered Python scripts used in the analysis.
- `Results/` contains the gene comparisons, enrichment tables, and figures.

## Setup

The original analysis environment used Python 3.14.4. Install the project
dependencies in a fresh Python environment that has a compatible interpreter.

```bash
python -m pip install -r requirements.txt
```

## Run the main analysis

Run these scripts from the project root in the order shown.

| Step | Script | Expected output |
|---|---|---|
| 1 | `python Scripts/02_data_quality.py` | Console checks for missing values, duplicates, and matching input order |
| 2 | `python Scripts/05_candidate_genes.py` | `Results/candidate_gene_heatmap.png` |
| 3 | `python Scripts/10_statistical_analysis.py` | `Results/paired_ttest_results.csv` |
| 4 | `python Scripts/11_prepare_gsea.py` | `Results/gsea_ranked_genes.rnk`, ranked by signed paired t-statistic |
| 5 | `python Scripts/14_refined_hallmark_gsea.py` | `Results/Hallmark_GSEA_10000/results.csv` |
| 6 | `python Scripts/17_refined_go_gsea.py` | `Results/GO_GSEA_10000/go_results.csv` |
| 7 | `python Scripts/18_kegg_gsea.py` | `Results/KEGG_GSEA/kegg_results.csv` |

The final Hallmark, GO, and KEGG runs use 10,000 gene-set permutations.
The scripts request libraries by name through GSEApy, so a rerun may
require Enrichr access or a local cache. The corresponding GMT snapshots
and saved result tables are included in the result folders.

## Hallmark ranking sensitivity

The comparison discussed in RQ2 and RQ3 used the same Hallmark GMT for
both rankings, with 1,000 gene-set permutations per ranking, a seed of 42,
gene-set sizes of 15–500, and GSEApy 1.3.2. The first ranking used the signed
paired t-statistic. The second used the mean drug-minus-control difference
across the five cell lines.

- [Three-pathway summary](Results/Hallmark_sensitivity_summary.csv)
- [Full paired t-statistic results](Results/Hallmark_sensitivity_paired_t.csv)
- [Full mean-difference results](Results/Hallmark_sensitivity_mean_difference.csv)

These tables are the saved comparison outputs from the sensitivity audit.
The main Hallmark table above contains the 10,000-permutation results.

## Supporting STRING analysis

The STRING summaries use the archived node-degree and edge TSVs in
`Results/STRING/`. Script 21 summarizes selected candidates in the same
expression workbooks. `Results/Final_candidate_ranking.csv` lists selected
candidates in descending STRING node degree.
"# Transcriptomic-Analysis-Systems-Biology-" 
