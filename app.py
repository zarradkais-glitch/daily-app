import streamlit as st

# Configuration de la page Streamlit en mode sombre
st.set_page_config(
    page_title="Dashboard Luxe", page_icon="✨", layout="centered"
)

# Inclusion du code HTML/CSS personnalisé
with open("index.html", "r", encoding="utf-8") as f:
  html_content = f.read()

st.components.v1.html(html_content, height=600, scrolling=True)
