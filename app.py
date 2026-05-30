import streamlit as st 
from datetime import datetime

st.sidebar.image("logo.png")
st.sidebar.title("Locadora de Veículos")
carro = st.sidebar.selectbox("Selecione o seu veículo: ", ["Mercedes","BMW","Ferrari","Impala 1967","Porsche"])
valores_diarias = {"Mercedes":280.0, "BMW":150.0, "Ferrari":180.0, "Impala 1967":250.0, "Porsche":240.0}

if carro == "Mercedes" :
    st.image("Mercedes.png")
    st.title("Mercedes Benz")
    st.write("AMG GT")

elif carro == "BMW": 
    st.image("BMW.png")
    st.title("BMW 540d")
    st.write("Limuzyna xDRIVE")


elif carro == "Ferrari":
    st.image("Ferrari.png", width=500)
    st.title("Ferrari F8")
    st.write("720v")

elif carro == "Impala 1967":
    st.image("Impala 1967.png")
    st.title("Impala 1967")
    st.write("Supernatural")

elif carro == "Porsche":
    st.image("Porsche.png", width=500)
    st.title("Porshce 718")
    st.write("Spyder RS")

st.title(carro)
#st.image(f"{carro}.png", width=500) para ir todas as imagens de uma vez, sem precisar colocar um por um.
valor_diaria = valores_diarias[carro]


data_inicio = st.datetime_input("Selecione o dia da retirada", datetime.now())
data_final = st.datetime_input("Selecione o dia de devolução", data_inicio)

if st.button("Calcular"):
    dias = (data_final - data_inicio).days
    valor_total = valor_diaria * dias
    st.subheader(f"Alugando {carro} por {dias} dias, o valor será {valor_total}")

