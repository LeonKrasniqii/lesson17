import streamlit as st

col1,col2,col3,col4,col5 =st.columns(5, gap="small",vertical_alignment="center")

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


st.sidebar.header("Sidebar")
st.sidebar.write("This is the sidebar")
st.sidebar.radio("Go to", ["Home","Contact Us","Settings"])

with st.form("my_form", clear_on_submit=True):
    name = st.text_input('name')
    surname = st.text_input('surname')
    age = st.slider('Age',min_value=0, max_value=100)
    email = st.text_input('Email')
    terms = st.checkbox('I agree to the terms and conditions')
    submit_button = st.form_submit_button(label='Submit')

if submit_button:
    st.write(f'Name:{name}')
    st.write(f'Age:{age}')
    st.write(f'Surname:{surname}')
    st.write(f'Email:{email}')

    if terms:
        st.write('You agreed to the terms and conditions')
    else:
        st.write('You didnt agree to the terms and conditions')




tab1,tab2,tab3 = st.tabs(["Tab1","Tab2","Tab3"])
with tab1:
    st.write("Hello this is Tab1")

with tab2:
    name = st.text_input('name')
    surname = st.text_input('surname')
    age = st.slider('Age',min_value=0, max_value=100)

with tab3:
        with  st.form("your_form", clear_on_submit=True):
            name = st.text_input('name')
            surname = st.text_input('surname')
            age = st.slider('Age',min_value=0, max_value=100)
            email = st.text_input('Email')
            terms = st.checkbox('I agree to the terms and conditions')
            submit_button = st.form_submit_button(label='Submit')

        if submit_button:
            st.write(f'Name:{name}')
            st.write(f'Age:{age}')
            st.write(f'Surname:{surname}')
            st.write(f'Email:{email}')

        if terms:
            st.write('You agreed to the terms and conditions')
        else:
            st.write('You didnt agree to the terms and conditions')
