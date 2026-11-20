import streamlit as st

st.title("Titulo del tema")

st.header("Titulo 1 del tema")

st.subheader("Subtitulo 1 del tema")

st.header("Titulo 2 del tema")

st.write("Un parrafo de ejemplo")

tab1, tab2 = st.tabs(["Pestaña 1", "Pestaña 2"])

with tab1:
    st.subheader("Subtitulo de la pestaña 1")
    st.write("Contenido de la pestaña 1")

with tab2:
    st.subheader("Subtitulo de la pestaña 2")   
    st.write("Contenido de la pestaña 2")

st.header("Titulo 3 del tema")