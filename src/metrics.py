import pandas as pd


def _filtrar_base(df: pd.DataFrame, categoria: str | None = None) -> pd.DataFrame:
    if categoria and categoria != "Todas":
        return df[df["categoria"] == categoria].copy()
    return df.copy()


def receita_total(df: pd.DataFrame, categoria: str | None = None) -> float:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    return round(float(concluidos["receita"].sum()), 2)


def total_pedidos(df: pd.DataFrame, categoria: str | None = None) -> int:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    return int(concluidos["pedido_id"].nunique())


def ticket_medio(df: pd.DataFrame, categoria: str | None = None) -> float:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    pedidos = concluidos["pedido_id"].nunique()
    if pedidos == 0:
        return 0.0
    return round(float(concluidos["receita"].sum() / pedidos), 2)


def clientes_unicos(df: pd.DataFrame, categoria: str | None = None) -> int:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    return int(concluidos["cliente_id"].nunique())


def taxa_cancelamento(df: pd.DataFrame, categoria: str | None = None) -> float:
    base = _filtrar_base(df, categoria)
    total = base["pedido_id"].nunique()
    if total == 0:
        return 0.0
    cancelados = base[base["status"] == "cancelado"]["pedido_id"].nunique()
    return round(float((cancelados / total) * 100), 2)


def receita_por_mes(df: pd.DataFrame, categoria: str | None = None) -> pd.DataFrame:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    agrupado = (
        concluidos.groupby("ano_mes", as_index=False)["receita"]
        .sum()
        .sort_values("ano_mes")
    )
    agrupado["receita"] = agrupado["receita"].round(2)
    return agrupado


def receita_por_canal(df: pd.DataFrame, categoria: str | None = None) -> list[dict]:
    base = _filtrar_base(df, categoria)
    concluidos = base[base["status"] == "concluido"]
    agrupado = (
        concluidos.groupby("canal", as_index=False)["receita"]
        .sum()
        .sort_values("receita", ascending=False)
    )
    agrupado["receita"] = agrupado["receita"].round(2)
    return agrupado.to_dict(orient="records")
