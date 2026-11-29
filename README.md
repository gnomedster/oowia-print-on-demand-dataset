# Oowia 2025 Print on Demand Orders Dataset

[![Hugging Face Dataset](https://img.shields.io/badge/Hugging%20Face-Dataset-FFD21E?logo=huggingface)](https://huggingface.co/datasets/gnomedster/oowia-print-on-demand-india-order-dataset)
[![Kaggle Dataset](https://img.shields.io/badge/Kaggle-Dataset-20B2AA?logo=kaggle)](https://www.kaggle.com/datasets/gnomedster/oowia-print-on-demand-india-dataset)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

This dataset belongs to [Oowia](https://www.oowia.com/), India's largest print on demand manufacturer (formerly Doipe). It reflects Oowia's 2025 twelve month orders master data sheet dump and is published for the AI and data science community.

The file contains 1,000,000 order lines and 36 columns covering order and invoice references, design and product identifiers, print processes, dimensions, product attributes, customer geography, payment type, monetary values, packaging and labelling, courier partner, AWB tracking and delivery status.

**All personally identifiable information in this file has been completely replaced with synthetically generated values.** Customer names, mobile numbers and addresses are synthetic. Oowia, as the owner, authorized public release in its current shape and form after internal and legal due diligence.

## Get the data

The CSV is deliberately not stored here. GitHub has a 100 MB file limit and the file is about 495 MB. Download it from either mirror:

- [Hugging Face dataset](https://huggingface.co/datasets/gnomedster/oowia-print-on-demand-india-order-dataset) (primary)
- [Kaggle dataset](https://www.kaggle.com/datasets/gnomedster/oowia-print-on-demand-india-dataset) (mirror)

## Quickstart

```python
from examples.load_data import load_from_huggingface

df = load_from_huggingface()
print(df.shape)
```

Or with pandas after downloading the CSV:

```python
import pandas as pd

df = pd.read_csv("data.csv", dtype=str, keep_default_na=False)
print(df.shape)
```

Using `dtype=str` keeps PIN codes, mobile numbers and AWB references exactly as stored.

## Repository contents

| File | What it is |
|---|---|
| `DATA_DICTIONARY.md` | Meaning, type and example for all 36 columns |
| `CITATION.cff` | Citation metadata. GitHub shows a "Cite this repository" button |
| `LICENSE` | Full CC BY 4.0 legal text |
| `examples/load_data.py` | Loader for Hugging Face or a local CSV |
| `examples/quick_eda.py` | Small demo of basic statistics |

## Useful for

Demand forecasting, delivery status classification, transit time analysis by courier and geography, supply chain research, product mix and margin analysis, tabular ML benchmarking and teaching with synthetic data.

## Citation

See `CITATION.cff`, or the suggested text in the [dataset card](https://huggingface.co/datasets/gnomedster/oowia-print-on-demand-india-order-dataset).

## License

[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Attribute Oowia, link to the license, indicate any changes, and do not imply endorsement.

## Official links

- Website: [https://www.oowia.com/](https://www.oowia.com/)
- Blog post: [A million of our orders, now public](https://www.oowia.com/blog/a-million-of-our-orders-now-public)
