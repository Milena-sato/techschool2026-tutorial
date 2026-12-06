import streamlit as st
st.set_page_config(
    page_title="Portal de Neurociência e Saúde Mental",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)
with st.sidebar:
    st.title("Navegação")
    st.page_link("streamlit_app.py", label="Início", icon="🧠")
    st.page_link("pages/1_Artigos_Cientificos.py", label="Artigos Científicos", icon="📚")
    st.page_link("pages/2_Diario_de_Mindfulness.py", label="Diário de Mindfulness", icon="🧘")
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
        "Respiração Diafragmática",
        "Escaneamento Corporal",
        "Atenção Plena na Caminhada",
        "Atenção Plena (Mindfulness)"
    ],
    "Duração Sugerida": ["5 minutos", "15 minutos", "10 minutos", "10 minutos"],
    "Foco Principal": [
        "Redução de estresse e ansiedade",
        "Consciência corporal e relaxamento",
        "Regulação atencional em movimento",
        "Foco no momento presente"
    ],
    "Vídeo": [
        "https://youtube.com/shorts/_0M4VMr3dxU?si=csFPkztpo...",
        "https://youtu.be/Zzjv7I9OOuw?si=_f_xUP4rrvI7TaD9",
        "https://youtu.be/j6B_OVGvxXk?si=jCjViIbqtrSppjBH",
        "https://youtu.be/wbDsUcjUK38?si=OInczCpMkCn6vY7..."
    ]
})

st.dataframe(
    df,
    hide_index=True,
    column_config={
        "Vídeo": st.column_config.LinkColumn("Acesso", display_text="Assistir")
    }
)

