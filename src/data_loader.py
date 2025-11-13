import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, Any, Optional

import pandas as pd

from .config import PACKAGE_SHOW_URL, DATASET_ID, RAW_DATA_DIR


def fetch_package_metadata(dataset_id: str = DATASET_ID) -> Dict[str, Any]:
    
    url = f"{PACKAGE_SHOW_URL}?id={dataset_id}"
    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
    except urllib.error.URLError as error:
        raise RuntimeError(f"Error fetching package metadata: {error}") from error

    if not data.get("success", False):
        raise RuntimeError(f"CKAN API returned success=False for id={dataset_id}")

    return data["result"]


def find_csv_resource(package_metadata: Dict[str, Any]) -> Dict[str, Any]:
    for res in package_metadata.get("resources", []):
        if str(res.get("format", "")).lower() == "csv":
            return res

    raise RuntimeError("No CSV resource found in package metadata.")


def load_transport_dataframe(
    dataset_id: str = DATASET_ID,
    save_local: bool = True,
    local_filename: Optional[str] = None,
) -> pd.DataFrame:
    
    package = fetch_package_metadata(dataset_id=dataset_id)
    csv_res = find_csv_resource(package)

    csv_url = csv_res.get("url")
    if not csv_url:
        
        csv_url = csv_res.get("download_url")

    if not csv_url:
        raise RuntimeError("CSV resource has no 'url' or 'download_url'.")

    df = pd.read_csv(csv_url)

    if save_local:
        RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
        if local_filename is None:
            
            base_name = csv_res.get("name") or csv_res.get("id") or "transport_data"
            local_filename = f"{base_name}.csv"

        local_path = RAW_DATA_DIR / local_filename
        df.to_csv(local_path, index=False)

    return df


if __name__ == "__main__":
    
    df_test = load_transport_dataframe(save_local=True)
    print(df_test.head())