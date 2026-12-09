import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Hola mundo de Martín", page_icon="👋")
st.title("Hola mundo de Martín 👋")

# 1. Saludo personalizado
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Bienvenido a mi primera app de Streamlit.")

# 2. Gráfica de barras controlada por un deslizador
st.header("2. Gráfica de barras")
multiplicador = st.slider("Mueve el control para cambiar las barras", 1, 10, 3)
datos = pd.DataFrame(
    {"Ventas": [4, 7, 2, 9, 5]},
    index=["Lun", "Mar", "Mié", "Jue", "Vie"],
)
st.bar_chart(datos * multiplicador)

# 3. Mapa con mi lugar favorito
st.header("3. Mi lugar favorito")
st.write("Monumento a la Patria, Paseo de Montejo — Mérida, Yucatán")
lugar = pd.DataFrame({"lat": [20.99504], "lon": [-89.61637]})
st.map(lugar, zoom=14)

# 4. Datos curiosos de Yucatán
st.header("4. Datos curiosos de Yucatán")
datos_curiosos = [
    "🦖 El cráter de Chicxulub, en la costa de Yucatán, lo dejó el asteroide "
    "que hace unos 66 millones de años provocó la extinción de los dinosaurios.",
    "💧 Yucatán casi no tiene ríos en la superficie: el agua corre bajo tierra "
    "y aflora en miles de cenotes.",
    "🏛️ Chichén Itzá fue elegida en 2007 como una de las Nuevas Siete "
    "Maravillas del Mundo.",
]
for dato in datos_curiosos:
    st.markdown(f"- {dato}")

# 5. Botón de globos
st.header("5. ¡Celebremos!")
if st.button("Lanzar globos 🎈"):
    st.balloons()
