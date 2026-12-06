import streamlit as st

# -------------------------------------------------
# 1️⃣ Título da página
st.title("Portal de Neurociência e Saúde Mental / Mindfulness")                     # Ex.: "Portfólio da Milena"

# 2️⃣ Foto de perfil (coloque a imagem na mesma pasta ou em uma subpasta "imagens/")
st.image("foto1.jpg", width=200)          # Ex.: "foto.jpg" ou "imagens/foto.jpg"

# 3️⃣ Texto de apresentação (pode usar markdown)
st.markdown("""Bem-vindo(a) ao **Portal de Neurociência e Saúde Mental**, um espaço dedicado a explorar práticas de mindfulness e bem-estar baseadas em evidências.

- **Formação:** Ciências Biológicas e Pós-graduação em Neurociência Aplicada à Educação
- **Habilidades:** Python, Streamlit, Análise de Dados e Pesquisa Científica
- **Projetos:** Diário de Mindfulness e Catálogo de Estudos em Neurociência""")

# 4️⃣ Links úteis (GitHub, LinkedIn, etc.)
st.write("[GitHub](https://github.com/milena-sato) | [LinkedIn](https://www.linkedin.com/in/milena-kimie-sato-947ba7230)")
st.audio("A Model of the Universe.mp3")
st.video("meditaçao.mp4")

# 5️⃣ (Opcional) Exibir um DataFrame ou gráfico simples
import pandas as pd

st.subheader("Práticas de Mindfulness e Benefícios Cognitivos")

df = pd.DataFrame({
    "Prática": [
        "[Respiração Diafragmática](https://youtube.com/shorts/_0M4VMr3dxU?si=csFPkztpcn6uFsEP)",
        "[Escaneamento Corporal](https://youtu.be/Zzjv7I9OOuw?si=_f_xUP4rrvI7TaD9)",
        "[Atenção Plena na Caminhada](https://youtu.be/j6B_OVGvxXk?si=jCjViIbqtrSppjBH)",
        "[Atenção Plena (Mindfulness)](https://youtu.be/wbDsUcjUK38?si=OInczCpMkCn6vY7D)"
    ],
    "Duração Sugerida": [
        "5 minutos",
        "15 minutos",
        "10 minutos",
        "10 minutos"
    ],
    "Foco Principal": [
        "Redução de estresse agudo",
        "Consciência interoceptiva",
        "Regulação atencional",
        "Foco no momento presente"
    ]
})

st.markdown(df.to_markdown(index=False))

import pandas as pd
import streamlit as st

st.title("Artigos e Curiosidades")

df_artigos = pd.DataFrame({
    "Título": [
        "[Mindfulness-based stress reduction and neural mechanisms](https://pubmed.ncbi.nlm.nih.gov/)",
        "[Atenção plena e funções executivas na educação](https://pubmed.ncbi.nlm.nih.gov/)",
        "[Neuroplasticity induced by meditation practices](https://pubmed.ncbi.nlm.nih.gov/)"
    ],
    "Foco": ["Estresse e Amígdala", "Controle Inibitório", "Neuroplasticidade"],
    "Ano": ["2023", "2024", "2025"]
})

busca = st.text_input("Filtrar artigos por palavra-chave:")

if busca:
    # Filtra linhas onde o título ou o foco contenham o texto digitado
    df_filtrado = df_artigos[
        df_artigos["Título"].str.contains(busca, case=False) |
        df_artigos["Foco"].str.contains(busca, case=False)
    ]
else:
    df_filtrado = df_artigos

st.markdown(df_filtrado.to_markdown(index=False))