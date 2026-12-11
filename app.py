from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Painel de SRAG no Brasil", layout="wide")
st.title("Painel de SRAG no Brasil")
st.caption("SIVEP-Gripe · Lote de 23/03/2026 · Dados de 2026 parciais")

arquivo = Path(__file__).parent / "data/ouro/srag_mensal_uf_classificacao.csv"

if not arquivo.is_file():
    st.error("Confira se o CSV da Ouro está em data/ouro/srag_mensal_uf_classificacao.csv.")
    st.stop()

dados = pd.read_csv(
    arquivo,
    sep=";",
    decimal=",",
    encoding="utf-8-sig",
    dtype={"classificacao_final": "Int64"},
)

a, b, c = st.columns(3)
ano = a.selectbox("Ano de notificação", ["Todos", *sorted(dados["ano_notificacao"].unique(), reverse=True)])
uf = b.selectbox("UF de residência", ["Todas", *sorted(dados["uf_residencia"].unique())])
classe = c.selectbox("Classificação final", ["Todas", *sorted(dados["descricao_classificacao"].unique())])

recorte = dados
if ano != "Todos":
    recorte = recorte[recorte["ano_notificacao"] == ano]
if uf != "Todas":
    recorte = recorte[recorte["uf_residencia"] == uf]
if classe != "Todas":
    recorte = recorte[recorte["descricao_classificacao"] == classe]

indicadores = {
    "notificacoes": "Notificações",
    "hospitalizacoes": "Hospitalizações",
    "internacoes_uti": "Internações em UTI",
    "obitos_srag": "Óbitos por SRAG",
}

for coluna, (campo, nome) in zip(st.columns(4), indicadores.items()):
    total = f"{recorte[campo].sum():,}".replace(",", ".")
    coluna.metric(nome, total)

if recorte.empty:
    st.info("Nenhum registro para essa combinação de filtros.")
    st.stop()

st.download_button(
    "Baixar CSV do filtro",
    recorte.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig"),
    file_name="srag_recorte.csv",
    mime="text/csv",
)

campo = st.selectbox("Indicador dos gráficos", list(indicadores), format_func=indicadores.get)
mes = pd.to_datetime({
    "year": recorte["ano_notificacao"],
    "month": recorte["mes_notificacao"],
    "day": 1,
})

st.subheader("Evolução mensal")
st.line_chart(recorte[campo].groupby(mes).sum(), color="#126C60")

st.subheader("Por UF de residência")
st.bar_chart(recorte.groupby("uf_residencia")[campo].sum(), color="#126C60")