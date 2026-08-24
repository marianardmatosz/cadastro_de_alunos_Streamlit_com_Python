import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Cadastro de Alunos", layout= "wide")

if "alunos" not in st.session_state:
    st.session_state.alunos = []

if "logado" not in st.session_state:
    st.session_state.logado = False

pag_login = st.Page("paginas/login.py", title="Login",
                    icon=":material/login:")

pag_cadastro = st.Page("paginas/cadastro.py", title= "Cadastro", 
                       icon=":material/person_add:", default= True )

pag_dashboard = st.Page("paginas/dashboard.py", title= "Dashboard", 
                        icon=":material/analytics:")

if st.session_state.logado:
    nav = st.navigation([pag_cadastro, pag_dashboard])
    with st.sidebar:
        st.write(f"{st.session_state.usuario}")
        if st.button("Sair"):
            st.session_state.logado = False
            st.rerun()
else:
    nav = st.navigation([pag_login])
nav.run()