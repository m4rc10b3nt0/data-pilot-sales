import pandas as pd
from src.metrics import (
    clientes_unicos,
    receita_por_canal,
    receita_total,
    taxa_cancelamento,
    ticket_medio,
    total_pedidos,
)

TOOLS = [
    {"name": "receita_total", "description": "Receita total de pedidos concluídos."},
    {"name": "total_pedidos", "description": "Quantidade de pedidos concluídos."},
    {"name": "ticket_medio", "description": "Ticket médio por pedido concluído."},
    {"name": "clientes_unicos", "description": "Clientes únicos em pedidos concluídos."},
    {"name": "taxa_cancelamento", "description": "Percentual de pedidos cancelados."},
    {"name": "receita_por_canal", "description": "Receita por canal de venda."},
]

CATEGORIAS = ["Casa Inteligente", "Utilidades", "Móveis", "Acessórios", "Eletrônicos"]


def _detectar_categoria(pergunta: str) -> str:
    texto = pergunta.lower()
    for cat in CATEGORIAS:
        if cat.lower() in texto:
            return cat
    return "Todas"


def responder_pergunta(pergunta: str, df: pd.DataFrame) -> tuple[str, list[str]]:
    cat = _detectar_categoria(pergunta)
    texto = pergunta.lower()

    chamadas: list[str] = []
    partes: list[str] = []

    if "cancel" in texto:
        taxa = taxa_cancelamento(df, cat)
        chamadas.append(f"taxa_cancelamento(categoria='{cat}')")
        partes.append(f"- Taxa de cancelamento ({cat}): **{taxa:.2f}%**")

    if "cliente" in texto:
        cli = clientes_unicos(df, cat)
        chamadas.append(f"clientes_unicos(categoria='{cat}')")
        partes.append(f"- Clientes únicos ({cat}): **{cli}**")

    if "ticket" in texto:
        tkt = ticket_medio(df, cat)
        chamadas.append(f"ticket_medio(categoria='{cat}')")
        partes.append(f"- Ticket médio ({cat}): **R$ {tkt:.2f}**")

    if "canal" in texto:
        canais = receita_por_canal(df, cat)
        chamadas.append(f"receita_por_canal(categoria='{cat}')")
        partes.append(f"- Receita por canal ({cat}): `{canais}`")

    if "pedido" in texto:
        ped = total_pedidos(df, cat)
        chamadas.append(f"total_pedidos(categoria='{cat}')")
        partes.append(f"- Pedidos concluídos ({cat}): **{ped}**")

    if "receita" in texto or not partes:
        rec = receita_total(df, cat)
        chamadas.append(f"receita_total(categoria='{cat}')")
        partes.insert(0, f"- Receita total ({cat}): **R$ {rec:.2f}**")

    resposta = "Simulação de resposta (sem OpenRouter):\n" + "\n".join(partes)
    return resposta, chamadas
