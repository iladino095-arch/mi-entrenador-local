import streamlit as st

# 1. Configuración de página e inyección de CSS para ocultar botones de desarrollo e icono de GitHub
st.set_page_config(page_title="Entrenador Local", page_icon="🏋️‍♂️")

ocultar_elementos = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .viewerBadge_container__1QS13 {display: none !important;}
    </style>
"""
st.markdown(ocultar_elementos, unsafe_allow_html=True)

# 2. Tu aplicación normal
st.title("🏋️‍♂️ Mi Entrenador Web en Python Local")
st.write("¡Corriendo de forma segura y privada!")

nombre = st.text_input("¿Cuál es tu nombre?")
minutos = st.number_input("¿Cuántos minutos entrenaste?", min_value=1, value=30)
opcion = st.selectbox("Ejercicio:", ["Correr 🏃‍♂️", "Caminar 🚶‍♂️", "Bicicleta 🚴‍♂️"])

if st.button("Calcular Calorías"):
    factores = {"Correr": 10, "Caminar": 4, "Bicicleta": 7}
    ejercicio_limpio = opcion.split()[0] 
    total = minutos * factores[ejercicio_limpio]
    
    st.success(f"¡Resultados para {nombre}!")
    st.metric(label=f"Calorías Totales en {ejercicio_limpio}", value=f"{total} kcal")
