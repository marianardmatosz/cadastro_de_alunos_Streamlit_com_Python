import streamlit as st
import os

st.title("Página de Login")

with st.form("form_login"):

    usuario = st.text_input("Usuário:")
    senha = st.text_input("Senha:", type="password")
    entrar = st.form_submit_button("Entrar")

if entrar:
    usuario_valido = os.getenv("ADMIN_USUARIO")
    senha_valida = os.getenv("ADMIN_SENHA")

    if usuario == usuario_valido and senha == senha_valida:
        st.session_state.logado = True
        st.session_state.usuario = usuario
        st.rerun()
    else:
        st.error("Usuário ou senha inválidos.")