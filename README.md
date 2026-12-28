# UPSC Civil Services interview marks by category, 2020–2025

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25420594.svg)](https://doi.org/10.5281/zenodo.25420594)
[![Licence: CC BY 4.0](https://img.shields.io/badge/data%20licence-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)

Statistical analysis of interview (personality test) marks awarded to **5,352 recommended
candidates** in the UPSC Civil Services Examination across six years, broken down by
category (General / OBC / SC / ST / EWS).

Every figure published at
[castefreeindia.com](https://castefreeindia.com/upsc-interview-marks-vs-caste-6-year-data-analysis-exposes-the-compensation-effect/)
is reproducible from this repository.

---

## Where the data comes from

The Union Public Service Commission publishes the final mark-sheet of every recommended
candidate after each Civil Services Examination. Those published PDFs are the sole source
for this analysis and are included here so the chain can be checked end to end:

| Year | Source file |
|---|---|
| 2020 | `upsc_marks_2020.pdf` |
| 2021 | `upsc_marks_2021.pdf` |
| 2022 | `upsc_marks_2022.pdf` |
| 2023 | `upsc_marks_2023.pdf` |
| 2024 | `upsc_marks_2024.pdf` |
| 2025 | `UPSC-Marks-2025_copy.pdf` |

No private, leaked or RTI-obtained data is used. No candidate is named in any output of
this analysis.

## What is in this repository

| Path | What it is |
|---|---|
| `upsc_interview_bias_analysis.ipynb` | The full analysis, start to finish |
| `outputs/raw_data.csv` | One row per recommended candidate, as parsed from the PDFs |
| `outputs/cleaned_data.csv` | The analysis dataset after the quality filters below |
| `outputs/descriptive_stats.csv` | Pooled and per-year descriptive statistics |
| `outputs/statistical_tests.csv` | Every test run, with statistics and p-values |
| `outputs/cohens_d_confidence_intervals.csv` | Effect sizes with bootstrap CIs |
| `outputs/regression_confidence_intervals.csv` | Regression coefficients with 95% CIs |
| `outputs/gap_stability_interactions.csv` | Year-interaction terms |
| `outputs/quintile_stratification_tests.csv` | Tests within written-mark quintiles |
| `outputs/rank_impact_simulation.csv` | Rank-movement simulation |
| `outputs/rank_margin_analysis.csv` | How tight the final rankings are |
| `outputs/data_quality_report.txt` | Parse counts, exclusions and checks |
| `pwbd_sensitivity.py` | v1.0.1 correction: gaps with and without PwBD candidates |
| `outputs/pwbd_sensitivity.csv` | Category gaps, all candidates vs excluding PwBD |
| `outputs/quintile_composition.csv` | Quintile counts and means, with PwBD separated |

## Method

Written and interview marks were parsed per candidate from the source PDFs, then compared
across categories both pooled and year by year.

Tests applied: one-way ANOVA; Welch's t-test (General vs all reserved); Tukey HSD
post-hoc pairwise comparisons; Kruskal-Wallis H; Mann-Whitney U (General vs each
category); OLS regression of interview on written marks with 95% confidence intervals;
category × year interaction terms with a joint F-test; and Cohen's d with bootstrap
confidence intervals.

Because interview marks are not normally distributed in every category, both parametric
and non-parametric tests are reported side by side rather than choosing whichever is
more favourable.

The analysis is additionally **stratified by written-mark quintile**, because candidates
are not evenly distributed across categories by written performance, and an unstratified
comparison would confound the two.

## Limitations — read before citing

**This dataset covers recommended candidates only.** UPSC publishes the marks of
candidates who were interviewed but not recommended only when they consent to disclosure
(the scheme formerly called the Public Disclosure Scheme, now Pratibha Setu). That list is
self-selected and is not part of this dataset. Conditioning on selection means
conditioning on a collider: written and interview marks jointly determine whether a
candidate appears in the data at all. This can induce a negative association between the
two inside the sample even where none exists in the interviewed population.

Consequences, stated plainly:

- The **category gap in interview marks among recommended candidates** is a direct
  measurement and does not depend on this caveat.
- Any claim of a **"compensation effect"** — higher interview marks offsetting lower
  written marks — is **suggestive only**, and is downgraded accordingly in the published
  analysis. It is consistent with selection on a collider and should not be read as
  evidence of intent.
- Nothing here identifies *why* a gap exists. Interviewer behaviour, candidate
  preparation, language of examination, and coaching access are all unmeasured here.

**PwBD candidates.** 198 candidates were recommended under the Persons with Benchmark
Disabilities provision, against separate, lower cut-offs; 137 of them are in the General
category. They are flagged in `is_pwbd`. Any comparison that ignores this column mixes
selection streams. See Corrections below.

Quintile stratification is a partial mitigation, not a fix. The honest summary is that
the data documents a **pattern in the published marks**, not a causal mechanism.

## Corrections

**v1.0.1 (28 December 2026)**

1. **The "Q1 reversal" was an artefact.** v1.0.0 and the original write-up reported that
   in the lowest written-mark quintile, reserved-category candidates scored *higher* at
   interview than General candidates. 80 of the 83 General candidates in Q1 are PwBD
   candidates, selected against separate cut-offs, so Q1 compared General candidates with
   disabilities against reserved-category candidates without them. Excluding PwBD
   candidates leaves 3 General candidates in Q1, too few to compare. In every quintile
   with a meaningful General comparison group (Q2 to Q5), General candidates receive
   higher interview marks. See `outputs/quintile_composition.csv`.
2. **Excluding PwBD candidates widens the pooled gaps.** SC 8.83 to 10.06 marks
   (95% CI 8.76 to 11.48), ST 9.26 to 10.64 (95% CI 8.79 to 12.60). The headline figures
   in v1.0.0 are therefore the conservative ones. See `outputs/pwbd_sensitivity.csv`.
3. **Non-recommended candidates.** v1.0.0 said UPSC does not publish marks for
   candidates interviewed but not recommended. It does, for those who opt in (Pratibha
   Setu). The limitation stands, because that list is self-selected.

The data files and all other outputs are unchanged. Reproduce the correction with:

```bash
python pwbd_sensitivity.py    # standard library only
```

## Reproducing

```bash
pip install pandas numpy scipy statsmodels matplotlib
jupyter notebook upsc_interview_bias_analysis.ipynb
```

Run top to bottom. Everything in `outputs/` is regenerated.

## How to cite

> Skeptical Indian (2026). *UPSC Civil Services interview marks by category, 2020–2025:
> statistical analysis of 5,352 recommended candidates.* Caste Free India.
> https://doi.org/10.5281/zenodo.25420594

That is the **concept DOI**: it always resolves to the newest version, so the reference
stays valid if the data is later corrected. To pin the exact release you used, cite the
version DOI instead — v1.0.0 is
[10.5281/zenodo.25420595](https://doi.org/10.5281/zenodo.25420595); v1.0.1 (the PwBD
correction) has its own version DOI on the Zenodo record.

Corrections and methodological criticism are welcome — open an issue. If you find an
error in the parsing or the statistics, it will be fixed and the correction noted.

## Licence

| What | Licence |
|---|---|
| Data and analytical outputs (`outputs/`) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see `LICENSE-DATA` |
| Notebook and any source code | MIT — see `LICENSE` |
| UPSC mark-sheet PDFs | Government of India publications, reproduced unmodified for verification. No copyright claimed. |

CC BY 4.0 permits commercial reuse, news organisations included. It asks only that you
credit the source and say whether you changed anything.
