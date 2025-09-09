import streamlit as st

def main():
   st.title("BMI Calculator")
   st.markdown("Ky është një kalkulator i thjeshtë për të llogaritur peshen e trupav")
   

def Container():
   st.header("Fut te dhenat e tua")
   col1, col2 = st.columns(2)

def col1():
        weight = st.number_input("Pesha (në kg):", min_value=1.0, step=0.5)
def col2():
        height = st.number_input("Gjatësia (në metra):", min_value=0.5, step=0.01)

def Container():
    st.subheader("Rezultati")

    if height > 0:
        bmi = weight / (height ** 2)
        st.metric(label="BMI Yt eshte:", value=round(bmi, 2))

        
        if bmi < 18.5:
            st.warning("Nën peshe")
        elif 18.5 <= bmi < 25:
            st.success("Peshë normale")
        elif 25 <= bmi < 30:
            st.info("Mbipeshë")
        else:
            st.error("Obezitet")
    else:
        st.info("Ju lutem futni një gjatësi të vlefshme.")


