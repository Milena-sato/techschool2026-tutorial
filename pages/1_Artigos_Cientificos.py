import sqlite3
import pandas as pd
import requests
import streamlit as st

# 1. Funções do Banco de Dados SQLite
def criar_conexao(db_path="portfolio.db"):
    return sqlite3.connect(db_path)

def criar_tabela():
    conn = criar_conexao()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS artigos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            ano TEXT,
            link TEXT
        )
    """)
    conn.commit()
    conn.close()

def inserir_artigo(titulo, ano, link):
    conn = criar_conexao()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO artigos (titulo, ano, link) VALUES (?, ?, ?)",
        (titulo, ano, link)
    )
    conn.commit()
    conn.close()

def obter_artigos():
    conn = criar_conexao()
    cur = conn.cursor()
    cur.execute("SELECT titulo, ano, link FROM artigos")
    rows = cur.fetchall()
    conn.close()
    return rows

criar_tabela()

# 2. Interface de Busca (PubMed)
st.title("Busca de Artigos Científicos (PubMed)")

term = st.text_input("Digite o tema de pesquisa:", value="mindfulness")

if st.button("Buscar"):
    url_search = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={term}&retmax=5&retmode=json"
    response = requests.get(url_search)

    if response.status_code == 200:
        data = response.json()
        ids = data["esearchresult"]["idlist"]

        if ids:
            ids_texto = ",".join(ids)
            url_summary = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={ids_texto}&retmode=json"
            res_summary = requests.get(url_summary).json()

            st.subheader(f"Resultados encontrados para '{term}':")
            for pmid in ids:
                artigo = res_summary["result"][pmid]
                titulo = artigo.get("title", "Título não disponível")
                ano = artigo.get("pubdate", "Data não disponível")[:4]
                link = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"

                st.markdown(f"- **[{titulo}]({link})** ({ano})")

                try:
                    inserir_artigo(titulo, ano, link)
                except Exception as e:
                    st.warning(f"⚠️ Não foi possível salvar o artigo: {e}")

            st.success("Artigos salvos no banco de dados local!")
        else:
            st.warning("Nenhum artigo encontrado para esse termo.")

# 3. Exibir e gerenciar os artigos salvos no banco de dados
st.divider()
st.subheader("Histórico de Artigos Salvos no Banco (SQLite)")

if st.button("Carregar artigos salvos"):
    rows = obter_artigos()
    if rows:
        df = pd.DataFrame(rows, columns=["Título", "Ano", "Link"])
        df = df.sort_values(by="Ano", ascending=False)
        df = df.drop_duplicates(subset=["Link"])

        st.dataframe(
            df,
            hide_index=True,
            column_config={
                "Link": st.column_config.LinkColumn(
                    "Acesso",
                    display_text="Abrir"
                )
            }
        )
    else:
        st.info("Nenhum artigo foi salvo ainda.")

if st.button("Limpar histórico de artigos"):
    conn = criar_conexao()
    cur = conn.cursor()
    cur.execute("DELETE FROM artigos")
    conn.commit()
    conn.close()
    st.success("🗑️ Histórico apagado.")