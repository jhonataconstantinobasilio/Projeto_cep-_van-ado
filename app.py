import streamlit as st 
from ferramentas import buscar_cep
import pandas as pd

st.sidebar.image("logo.png")
st.sidebar.title("CEP Aladin")
cep = st.sidebar.text_input("Digitte o CEP que deseja consultar")

if st.sidebar.button("consultar"):
    dados = buscar_cep(cep)
    lat = dados.get("lat")# pega a lat de dados
    ing = dados.get("ing")# pega a ing de dados

    coordenadas = pd.DataFrame({"latitude":[lat], "longitude":[ing]})
    st.map(coordenadas, zoom=15, color="#04EBDF")
    st.json(dados)
