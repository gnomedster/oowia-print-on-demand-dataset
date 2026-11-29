"""Load the Oowia 2025 print on demand orders dataset."""

from pathlib import Path
from typing import Optional, Union

import pandas as pd

HF_REPO_ID = "gnomedster/oowia-print-on-demand-india-order-dataset"
HF_FILENAME = "data.csv"


def load_from_huggingface(
    cache_dir: Optional[Union[str, Path]] = None,
) -> pd.DataFrame:
    """Download data.csv from the Hugging Face dataset repo and return it."""
    try:
        from huggingface_hub import hf_hub_download
    except ImportError as exc:
        raise SystemExit(
            "Install the hub client first: pip install huggingface_hub pandas"
        ) from exc

    path = hf_hub_download(
        repo_id=HF_REPO_ID,
        filename=HF_FILENAME,
        repo_type="dataset",
        cache_dir=str(cache_dir) if cache_dir is not None else None,
    )
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def load_from_local(path: Union[str, Path]) -> pd.DataFrame:
    """Read a local copy of data.csv."""
    return pd.read_csv(path, dtype=str, keep_default_na=False)


if __name__ == "__main__":
    df = load_from_huggingface()
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(df.head().to_string(index=False))
