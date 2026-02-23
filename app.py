import streamlit as st
import pandas as pd

# =====================================
# CONFIGURACIÓN INICIAL
# =====================================

st.set_page_config(page_title="Proyecto Módulo 1", layout="wide")

# Inicializar lista en memoria
if "actividades" not in st.session_state:
    st.session_state.actividades = []

# =====================================
# FUNCIONES (Ejercicio 3)
# =====================================

def calcular_retorno(actividad, tasa, meses):
    return actividad["presupuesto"] * tasa * meses

# =====================================
# CLASE (Ejercicio 4 - POO)
# =====================================

class Actividad:
    def __init__(self, nombre, tipo, presupuesto, gasto_real):
        self.nombre = nombre
        self.tipo = tipo
        self.presupuesto = presupuesto
        self.gasto_real = gasto_real

    def esta_en_presupuesto(self):
        return self.gasto_real <= self.presupuesto

    def mostrar_info(self):
        return {
            "Nombre": self.nombre,
            "Tipo": self.tipo,
            "Presupuesto": self.presupuesto,
            "Gasto Real": self.gasto_real
        }

# =====================================
# MENÚ LATERAL
# =====================================

st.sidebar.title("📌 Menú de Navegación")

opcion = st.sidebar.selectbox(
    "Seleccione una opción",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

# =====================================
# HOME
# =====================================

if opcion == "Home":

    st.title("📊 Proyecto Módulo 1 – Fundamentos de Programación")

    st.markdown("---")

    st.subheader("👨‍🎓 Información del Proyecto")
    st.write("**Nombre:** Denis Renzo Caparachin Condor")
    st.write("**Curso:** Python for Analytics – Módulo 1")
    st.write("**Año:** 2026")

    st.subheader("🎯 Objetivo")
    st.write(
        "Desarrollar una aplicación interactiva en Streamlit aplicando "
        "variables, estructuras de datos, control de flujo, funciones, "
        "programación funcional y programación orientada a objetos."
    )

    st.subheader("🛠 Tecnologías utilizadas")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Pandas")

# =====================================
# EJERCICIO 1
# =====================================

elif opcion == "Ejercicio 1":

    st.title("💰 Ejercicio 1 – Control de Presupuesto")
    st.markdown("---")

    presupuesto = st.number_input("Ingrese el presupuesto", min_value=0.0)
    gasto = st.number_input("Ingrese el gasto", min_value=0.0)

    if st.button("Evaluar presupuesto"):

        diferencia = presupuesto - gasto

        if gasto <= presupuesto:
            st.success("✅ El gasto está dentro del presupuesto")
        else:
            st.error("❌ El presupuesto fue excedido")

        st.info(f"Diferencia: {diferencia}")

# =====================================
# EJERCICIO 2
# =====================================

elif opcion == "Ejercicio 2":

    st.title("📋 Ejercicio 2 – Registro de Actividades")
    st.markdown("---")

    nombre = st.text_input("Nombre de la actividad")
    tipo = st.selectbox("Tipo de actividad", ["Operativa", "Inversión", "Administrativa"])
    presupuesto = st.number_input("Presupuesto", min_value=0.0)
    gasto_real = st.number_input("Gasto real", min_value=0.0)

    if st.button("Agregar actividad"):

        if nombre == "":
            st.warning("Debe ingresar un nombre para la actividad.")
        else:
            actividad = {
                "nombre": nombre,
                "tipo": tipo,
                "presupuesto": presupuesto,
                "gasto_real": gasto_real
            }
            st.session_state.actividades.append(actividad)
            st.success("Actividad agregada correctamente.")

    if len(st.session_state.actividades) > 0:

        df = pd.DataFrame(st.session_state.actividades)
        st.subheader("📊 Actividades registradas")
        st.dataframe(df, use_container_width=True)

        st.subheader("📈 Evaluación de presupuesto")

        for act in st.session_state.actividades:
            if act["gasto_real"] <= act["presupuesto"]:
                st.success(f"{act['nombre']} → Dentro del presupuesto")
            else:
                st.error(f"{act['nombre']} → Presupuesto excedido")

    else:
        st.info("No hay actividades registradas aún.")

# =====================================
# EJERCICIO 3
# =====================================

elif opcion == "Ejercicio 3":

    st.title("📈 Ejercicio 3 – Cálculo de Retorno Esperado")
    st.markdown("---")

    if len(st.session_state.actividades) == 0:
        st.warning("Primero debe registrar actividades en el Ejercicio 2.")
    else:
        tasa = st.slider("Seleccione la tasa", 0.0, 1.0, 0.1)
        meses = st.number_input("Número de meses", min_value=1)

        if st.button("Calcular retornos"):

            retornos = list(
                map(
                    lambda act: calcular_retorno(act, tasa, meses),
                    st.session_state.actividades
                )
            )

            st.subheader("📊 Resultados")

            for i, retorno in enumerate(retornos):
                st.write(
                    f"{st.session_state.actividades[i]['nombre']} → "
                    f"Retorno esperado: {round(retorno,2)}"
                )

# =====================================
# EJERCICIO 4 (POO)
# =====================================

elif opcion == "Ejercicio 4":

    st.title("🏗 Ejercicio 4 – Programación Orientada a Objetos")
    st.markdown("---")

    if len(st.session_state.actividades) == 0:
        st.warning("Primero debe registrar actividades en el Ejercicio 2.")
    else:
        objetos = [Actividad(**act) for act in st.session_state.actividades]

        for obj in objetos:

            st.subheader(f"Actividad: {obj.nombre}")

            info = obj.mostrar_info()
            st.write(info)

            if obj.esta_en_presupuesto():
                st.success("✅ La actividad cumple el presupuesto")
            else:
                st.error("❌ La actividad excede el presupuesto")

