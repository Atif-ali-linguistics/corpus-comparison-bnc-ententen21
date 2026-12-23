# Comparative Corpus Analysis: "the said" in BNC vs. enTenTen21

A small-scale, reproducible Python (`pandas`) project comparing the sample frequency and register/domain distribution of the phrase **"the said"** across two Sketch Engine concordance exports:
* **BNC (British National Corpus):** 1990s British English (300 concordance rows)
* **enTenTen21:** Modern Web English (300 concordance rows)

## Objective
To clean raw POS-tagged concordance exports, normalize casing and whitespace inconsistencies, filter matching `"the said"` instances, and examine how their distribution compares across traditional registers (BNC) and web domains (enTenTen21).

## Repository Structure
* `bnc_exploration.py` — Initial data inspection (`.shape`, `.head()`), KWIC cleaning, category counting (`.nunique()`), filtering, and register breakdown for the BNC sample.
* `ententen21_exploration.py` — Same exploration and web domain breakdown (84 unique domains) for the enTenTen21 sample.
* `compare_corpora.py` — Side-by-side comparison of matching counts, sample percentages, and top registers/domains across both corpora.

## Methodology
1. **Data Loading:** Reads Sketch Engine CSV concordance exports using `pd.read_csv(..., skiprows=6)` to skip metadata header rows.
2. **Text Normalization:** Strips leading/trailing whitespace and lowercases the `KWIC` column to prevent duplicate categories caused by spacing or capitalization differences.
3. **Filtering:** Uses `.str.startswith("the/dt  said")` to capture POS-tagged variants sharing this prefix.
4. **Comparison:** Computes matching counts, sample percentages, and top register/domain frequencies using `len()` and `value_counts()`.

## Key Findings (300-Row Samples)
| Metric | BNC (1990s British English) | enTenTen21 (Modern Web English) |
| :--- | :--- | :--- |
| **Sample Size** | 300 rows | 300 rows |
| **Matching Rows** | 118 | 120 |
| **Share of Sample** | 39.3% | 40.0% |
| **Dominant Sources** | Written books & periodicals (104/118, 88.1%) | Legal & historical domains (`nolo.com`, `kenyalaw.org`, `british-history.ac.uk`, `ulii.org`) |

**Linguistic Observation:** Within these 300-row concordance samples, *"the said"* is heavily concentrated in formal written registers (BNC) and legal/historical web domains (enTenTen21). While these small samples do not prove the phrase's absence from everyday speech or establish full diachronic stability, they suggest a persistent association with formal written and legal-historical contexts.

## Limitations & Data Note
* Raw BNC and enTenTen21 CSV exports are excluded from this repository to respect corpus licensing terms.
* Results reflect 300-row concordance samples rather than full-corpus frequencies, and the two samples are not directly comparable population datasets.

## How to Run
1. Install `pandas`:
   ```bash
   pip install pandas
   ```
2. Place your Sketch Engine CSV exports in the same folder as the scripts and update the CSV filenames inside `pd.read_csv(...)` to match your local files.
3. Run:
   ```bash
   python compare_corpora.py
   ```
