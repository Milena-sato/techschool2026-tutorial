import requests
import streamlit as st

st.title("Busca de Artigos Científicos (PubMed)")

# 1. Campo para o usuário digitar qualquer termo (em inglês)
term = st.text_input("Digite o tema de pesquisa:", value="mindfulness")

if st.button("Buscar"):
    # Passo A: Busca os IDs (esearch) - exatamente como você já fez!
    url_search = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={term}&retmax=5&retmode=json"
    response = requests.get(url_search)

    if response.status_code == 200:
        data = response.json()
        ids = data["esearchresult"]["idlist"]

        if ids:
            # Passo B: Busca os títulos usando os IDs encontrados (esummary)
            ids_texto = ",".join(ids)
            url_summary = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={ids_texto}&retmode=json"
            res_summary = requests.get(url_summary).json()

            st.subheader(f"Resultados encontrados para '{term}':")
            for pmid in ids:
                artigo = res_summary["result"][pmid]
                titulo = artigo["title"]
                ano = artigo["pubdate"]
                link = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"

                # Exibe o título como link clicável
                st.markdown(f"- **[{titulo}]({link})** ({ano})")
        else:
            st.warning("Nenhum artigo encontrado para esse termo.")