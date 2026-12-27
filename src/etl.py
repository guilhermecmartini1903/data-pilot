from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "sales.csv"
CLEAN_PATH = BASE_DIR / "data" / "sales_clean.csv"

def prepare_data(raw_path: Path = RAW_PATH, clean_path: Path = CLEAN_PATH) -> pd.DataFrame:
    df = pd.read_csv(raw_path).drop_duplicates()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["status"] = (
        df["status"].astype(str).str.strip().str.lower()
        .str.normalize("NFKD").str.encode("ascii", errors="ignore").str.decode("utf-8")
    )
    df["category"] = df["category"].astype(str).str.strip().str.title()
    df["city"] = df["city"].astype(str).str.strip().str.title()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0.0)
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["year_month"] = df["date"].dt.to_period("M").astype(str)

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    df_to_save = df.copy()
    df_to_save["date"] = df_to_save["date"].dt.strftime("%Y-%m-%d")
    for col in ["quantity", "unit_price", "revenue"]:
        df_to_save[col] = df_to_save[col].map(lambda v: f"{v:.2f}".replace(".", ","))
    df_to_save.to_csv(clean_path, sep=";", index=False)
    return load_clean_data(clean_path)

def load_clean_data(clean_path: Path = CLEAN_PATH) -> pd.DataFrame:
    if not clean_path.exists():
        return prepare_data(RAW_PATH, clean_path)
    df = pd.read_csv(clean_path, sep=";", decimal=",")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ["quantity", "unit_price", "revenue"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)
    return df
