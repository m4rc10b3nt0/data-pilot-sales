import plotly.express as px
import streamlit as st

from src.agent import responder_pergunta
from src.data_prep import prepare_and_load_data
from src.metrics import (
    clientes_unicos,
    receita_por_canal,
    receita_por_mes,
    receita_total,
    taxa_cancelamento,
    ticket_medio,
    total_pedidos,
)

st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")

df, audit = prepare_and_load_data()

st.sidebar.title("Data Pilot")
menu = st.sidebar.radio("Navegação", ["Painel", "Chat com os Dados"])
st.sidebar.caption(
    f"Base limpa: {audit['linhas_limpas']} pedidos válidos "
    f"({audit['datas_invalidas_removidas']} data inválida removida)."
)

if menu == "Painel":
    st.title("📊 Data Pilot — Painel de Vendas")

    categorias = ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())
    categoria_selecionada = st.selectbox("Filtrar por categoria", categorias)

    rec = receita_total(df, categoria_selecionada)
    ped = total_pedidos(df, categoria_selecionada)
    ticket = ticket_medio(df, categoria_selecionada)
    clientes = clientes_unicos(df, categoria_selecionada)
    cancel_rate = taxa_cancelamento(df, categoria_selecionada)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Receita Total", f"R$ {rec:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    c2.metric("Pedidos Concluídos", ped)
    c3.metric("Ticket Médio", f"R$ {ticket:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    c4.metric("Clientes Únicos", clientes)
    c5.metric("Taxa de Cancelamento", f"{cancel_rate:.2f}%".replace(".", ","))

    st.subheader("Receita Mensal (Pedidos Concluídos)")
    df_mes = receita_por_mes(df, categoria_selecionada)
    if df_mes.empty:
        st.info("Sem pedidos concluídos para o filtro selecionado.")
    else:
        fig = px.bar(
            df_mes,
            x="ano_mes",
            y="receita",
            labels={"ano_mes": "Mês", "receita": "Receita (R$)"},
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Receita por Canal (Melhoria)")
    df_canal = receita_por_canal(df, categoria_selecionada)
    if df_canal:
        st.dataframe(df_canal, use_container_width=True)

else:
    st.title("💬 Conversa com os Dados (Modo Simulado)")
    st.info(
        "Simulação de tool calling: nenhuma chave ou conexão externa com o OpenRouter é usada. "
        "As respostas abaixo vêm diretamente das funções em src/metrics.py."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    pergunta = st.chat_input("Ex.: Qual a receita total de Móveis e a taxa de cancelamento?")
    if pergunta:
        st.session_state.messages.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        resposta, tools_usadas = responder_pergunta(pergunta, df)
        texto_final = f"{resposta}\n\n*Ferramentas simuladas:* `{'`, `'.join(tools_usadas)}`"

        st.session_state.messages.append({"role": "assistant", "content": texto_final})
        with st.chat_message("assistant"):
            st.markdown(texto_final)
