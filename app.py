import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Chá de Casa Nova", page_icon="🎁")

# ------------------ BANCO ------------------
conn = sqlite3.connect("presentes.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS presentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    presente TEXT UNIQUE,
    escolhido_por TEXT
)
""")
conn.commit()

# ------------------ PRESENTES INICIAIS ------------------
presentes_iniciais = [
    "Jogo de panelas",
    "Liquidificador",
    "Toalhas",
    "Jogo de pratos",
    "Cafeteira"
]

for p in presentes_iniciais:
    try:
        cursor.execute(
            "INSERT INTO presentes (presente) VALUES (?)",
            (p,)
        )
    except:
        pass

conn.commit()

# ------------------ MENU ------------------
aba = st.sidebar.selectbox(
    "Menu",
    ["🎁 Escolher Presente", "🔐 Área Admin"]
)

# ------------------ TELA CONVIDADOS ------------------
if aba == "🎁 Escolher Presente":
    st.title("💖 Lista de Presentes - Chá de Casa Nova | 💍 Thayla & Mateus")

    nome = st.text_input("Seu nome")

    df_disp = pd.read_sql(
        "SELECT presente FROM presentes WHERE escolhido_por IS NULL",
        conn
    )

    if df_disp.empty:
        st.success("Todos os presentes já foram escolhidos 💖")
    else:
        presente = st.selectbox(
            "Escolha um presente",
            df_disp["presente"]
        )

        if st.button("Confirmar presente"):
            if nome.strip() == "":
                st.warning("Informe seu nome.")
            else:
                cursor.execute(
                    "UPDATE presentes SET escolhido_por = ? WHERE presente = ?",
                    (nome, presente)
                )
                conn.commit()

                st.success(f"🎉 Obrigada, {nome}! Você escolheu: **{presente}**")
                st.rerun()

# ------------------ TELA ADMIN ------------------
if aba == "🔐 Área Admin":
    st.title("🔐 Área Administrativa")

    senha = st.text_input("Digite a senha", type="password")

    if senha == "admin123":
        df_admin = pd.read_sql(
            "SELECT presente, escolhido_por FROM presentes",
            conn
        )

        st.subheader("📋 Presentes escolhidos")
        st.dataframe(df_admin)

        # Exportar Excel
        excel = df_admin.to_excel(index=False, engine="openpyxl")

        st.download_button(
            label="📥 Baixar lista em Excel",
            data=excel,
            file_name="lista_presentes_cha.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.info("Acesso restrito.")
