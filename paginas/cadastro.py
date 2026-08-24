import streamlit as st
import pandas as pd

st.title("Cadastro de Alunos")
st.write("Bem-Vindo ao meu sistema!")

if "alunos" not in st.session_state:
    st.session_state.alunos = []

with st.form("form_cadastro", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)

    nome = st.text_input("Nome do aluno:")
    curso = st.selectbox("Curso:", ["Informática", "ADS", "Eletrônica Industrial", "Engenharia da Computação"])
    nota = st.slider("Nota:", 0.0, 10.0, 7.0, step=0.5)

    enviado = st.form_submit_button("Cadastrar")

if enviado:
    if nome.strip() == "":
        st.warning("Informe o nome do aluno.")
    else:
        st.session_state.alunos.append(
        {"Nome": nome, "Curso": curso, "Nota": nota}
        )
        st.success(f"{nome} cadastrado(a) no curso {curso} com nota {nota}!")
