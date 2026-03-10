import os
import pandas as pd

# fallback paths for local testing
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def read_csv_local(filename: str) -> pd.DataFrame:
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Local CSV not found: {path}")
    return pd.read_csv(path)


def normalize_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    # lower-case column names
    df = df.copy()
    df.columns = [c.lower().strip() for c in df.columns]

    # attempt to parse dates in any column containing 'date'
    for col in df.columns:
        if "date" in col:
            try:
                df[col] = pd.to_datetime(df[col], format=None, errors="coerce")
            except Exception:
                pass

    # trim whitespace and lower case text
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip().str.lower()
        df[col] = df[col].replace({"nan": pd.NA})

    return df


def load_board_data(board_name: str, monday_client=None) -> pd.DataFrame:
    """Attempt to load data from monday; fall back to local CSV if needed."""
    if monday_client:
        try:
            # placeholder: mapping names->IDs might be user-configured
            board_id = int(os.getenv(f"MONDAY_BOARD_{board_name.upper()}", 0))
            if board_id > 0:
                items = monday_client.get_board_items(board_id)
                records = []
                for item in items:
                    rec = {"item_id": item["id"], "name": item.get("name")}
                    for col in item.get("column_values", []):
                        rec[col["id"]] = col.get("text")
                    records.append(rec)
                df = pd.DataFrame(records)
            else:
                raise ValueError("board_id not set")
        except Exception as e:
            print(f"monday load failed ({e}), falling back to CSV")
            df = read_csv_local(f"{board_name}.csv")
    else:
        df = read_csv_local(f"{board_name}.csv")
    return normalize_dataframe(df)
