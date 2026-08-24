import streamlit as st
import pandas as pd


st.divider()
st.header("Alunos cadastrados")

if st.session_state.alunos:
    df = pd.DataFrame(st.session_state.alunos)

    m1, m2 = st.columns(2)
    m1.metric("Total de alunos", len(df))
    m2.metric("Média da turma", f"{df['Nota'].mean():.1f}")

    st.dataframe(df, use_container_width=True)
    st.bar_chart(df.set_index("Nome")["Nota"])
else:
    st.info("Nunhum aluno Cadastrado ainda.")