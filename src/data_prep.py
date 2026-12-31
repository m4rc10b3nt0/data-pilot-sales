from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/sales.csv")
CLEAN_PATH = Path("data/sales_clean.csv")


def prepare_and_load_data(
    raw_path: Path = RAW_PATH,
    clean_path: Path = CLEAN_PATH,
) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(raw_path, skipinitialspace=True)

    df.columns = [col.strip() for col in df.columns]
    text_cols = ["pedido_id", "produto", "categoria", "cliente_id", "cidade", "canal", "status"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    total_bruto = len(df)
    df = df.drop_duplicates(subset=["pedido_id"], keep="first").copy()

    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    invalid_dates = int(df["data"].isna().sum())
    df = df.dropna(subset=["data"]).copy()

    df["status"] = (
        df["status"]
        .str.lower()
        .str.normalize("NFKD")
        .str.encode("ascii", errors="ignore")
        .str.decode("utf-8")
    )
    df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce")
    df["preco_unitario"] = pd.to_numeric(df["preco_unitario"], errors="coerce")
    df = df.dropna(subset=["quantidade", "preco_unitario"]).copy()

    df["receita"] = (df["quantidade"] * df["preco_unitario"]).round(2)
    df["ano_mes"] = df["data"].dt.to_period("M").astype(str)

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(clean_path, sep=";", decimal=",", index=False)

    df_clean = pd.read_csv(clean_path, sep=";", decimal=",")
    df_clean["data"] = pd.to_datetime(df_clean["data"], errors="coerce")

    audit = {
        "linhas_brutas": total_bruto,
        "linhas_limpas": len(df_clean),
        "datas_invalidas_removidas": invalid_dates,
    }
    return df_clean, audit
