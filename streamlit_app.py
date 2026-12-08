from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Painel financeiro", layout="wide")

# Painel financeiro em HTML, na mesma pasta deste arquivo.
st.iframe(Path(__file__).with_name("painel_financeiro_streamlit.html"), height=1400)
