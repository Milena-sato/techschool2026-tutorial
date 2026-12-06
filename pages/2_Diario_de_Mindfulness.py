import sqlite3
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Diário de Mindfulness", page_icon="🧘", layout="wide")

st.title("🧘 Diário de Práticas de Mindfulness")
st.markdown("Registe as suas sessões diárias de meditação e acompanhe a evolução do seu foco e bem-estar.")

# Conexão e criação da tabela no banco de dados SQLite
conn = sqlite3.connect("portfolio.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS diario_mindfulness (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT,
        pratica TEXT,
        duracao_min INTEGER,
        humor_antes TEXT,
        humor_depois TEXT,
        observacoes TEXT
    )
""")
conn.commit()

# Formulário de entrada de dados
with st.form("form_mindfulness", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        data_pratica = st.date_input("Data da prática", value=date.today())
        pratica = st.selectbox(
            "Tipo de prática",
            [
                "Respiração Diafragmática",
                "Escaneamento Corporal (Body Scan)",
                "Atenção Plena na Caminhada",
                "Meditação Guiada",
                "Atenção Aberta"
            ]
        )
        duracao = st.number_input("Duração (minutos)", min_value=1, max_value=180, value=10)
    with col2:
        humor_antes = st.selectbox("Estado mental antes", ["Agitado / Ansioso", "Cansado", "Neutro", "Calmo", "Focado"])
        humor_depois = st.selectbox("Estado mental depois", ["Calmo", "Focado", "Revigorado", "Neutro", "Ainda agitado"])
        observacoes = st.text_area("Observações da sessão (opcional)", placeholder="Ex.: Maior facilidade para retornar o foco à respiração...")

    enviado = st.form_submit_button("Guardar Registo")

    if enviado:
        cursor.execute(
            """
            INSERT INTO diario_mindfulness (data, pratica, duracao_min, humor_antes, humor_depois, observacoes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (str(data_pratica), pratica, duracao, humor_antes, humor_depois, observacoes)
        )
        conn.commit()
        st.success("Prática registada com sucesso!")

# Exibição dos registos salvos em tabela
st.subheader("Histórico de Sessões")
df_historico = pd.read_sql_query("SELECT data AS Data, pratica AS Prática, duracao_min AS 'Duração (min)', humor_antes AS 'Antes', humor_depois AS 'Depois', observacoes AS Observações FROM diario_mindfulness ORDER BY id DESC", conn)
conn.close()

if not df_historico.empty:
    st.dataframe(df_historico, hide_index=True, use_container_width=True)
else:
    st.info("Ainda não existem sessões registadas. Preencha o formulário acima para adicionar a primeira!")