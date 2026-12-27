import plotly.express as px
import streamlit as st
from src.agent import ask_agent
from src.etl import load_clean_data, prepare_data
from src.metrics import (
    average_revenue_per_customer, average_ticket, cancellation_rate,
    monthly_revenue, top_cities_revenue, total_orders, total_revenue, unique_customers,
)

st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")
st.title("Data Pilot — Painel & Chat de Vendas")
df = load_clean_data()
menu = st.sidebar.radio("Menu", ["Painel de Vendas", "Conversar com os Dados"])

if st.sidebar.button("Reprocessar ETL (sales.csv)"):
    df = prepare_data()
    st.sidebar.success("Base limpa atualizada.")

if menu == "Painel de Vendas":
    categories = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
    selected = st.selectbox("Filtrar por categoria", categories)

    c1, c2, c3 = st.columns(3)
    c1.metric("Receita Total", f"R$ {total_revenue(selected)['receita_total']:,.2f}")
    c2.metric("Pedidos Concluídos", total_orders(selected)["pedidos_concluidos"])
    c3.metric("Ticket Médio", f"R$ {average_ticket(selected)['ticket_medio']:,.2f}")

    c4, c5, c6 = st.columns(3)
    c4.metric("Clientes Únicos", unique_customers(selected)["clientes_unicos"])
    c5.metric("Taxa de Cancelamento", f"{cancellation_rate(selected)['taxa_cancelamento_pct']:.2f}%")
    c6.metric("Receita Média / Cliente", f"R$ {average_revenue_per_customer(selected)['receita_media_por_cliente']:,.2f}")

    st.plotly_chart(px.bar(monthly_revenue(selected), x="year_month", y="revenue", title="Receita Mensal"), use_container_width=True)
    st.plotly_chart(px.bar(top_cities_revenue(selected, 5), x="city", y="revenue", title="Top 5 Cidades por Receita"), use_container_width=True)
else:
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    prompt = st.chat_input("Pergunte sobre vendas, categorias, cidades ou períodos...")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            try:
                answer, tools_used = ask_agent(prompt)
                if tools_used:
                    st.caption(f"Ferramentas chamadas: {', '.join(tools_used)}")
                st.markdown(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            except Exception as exc:
                st.error(f"Falha temporária na chamada ao modelo: {exc}")
