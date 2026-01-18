import streamlit as st
import pandas as pd

st.set_page_config(page_title="Chá de Casa Nova", page_icon="🎁")

st.title("💖 Lista de Presentes - Chá de Casa Nova | Thayla & Mateus 💍")

# Carregar lista
df = pd.read_csv("presentes.csv")

# Mostrar presentes disponíveis
disponiveis = df[df["escolhido_por"].isna()]


if disponiveis.empty:
    st.success("Todos os presentes já foram escolhidos 💖")
else:
    nome = st.text_input("Seu nome")


    st.subheader("Presentes disponíveis")

    presente = st.selectbox(
        "Escolha um presente",
        disponiveis["presente"]
    )

    if st.button("Confirmar presente"):
        if nome.strip() == "":
            st.warning("Por favor, informe seu nome.")
        else:
            df.loc[df["presente"] == presente, "escolhido_por"] = nome
            df.to_csv("presentes.csv", index=False)

            st.success(f"🎉 Obrigada, {nome}! Você escolheu: **{presente}**")
            st.rerun()