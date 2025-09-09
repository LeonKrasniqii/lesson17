import streamlit as st

col1,col2,col3,col4,col5 =st.coulmns(5, gap="small")

with col1:
    st.header("Kolumi1")
    st.write("Ky eshte kolumi1")

with col2:
    st.header("Kolumi2")
    st.write("Ky eshte kolumi2")

with col3:
    st.header("Kolumi3")
    st.write("Ky eshte kolumi3")

with col4:
    st.header("Kolumi4")
    st.write("Ky eshte kolumi4")

with col5:
    st.header("Kolumi5")
    st.write("Ky eshte kolumi5")

with st.container:
    st.header("The Container")
    st.write("Ky eshte Containeri")

st.write("Ky eshte Containerii Jonee")




