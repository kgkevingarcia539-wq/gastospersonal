import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Analizador de Gastos",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Analizador de Gastos Personales")

categorias = {
    "Comida": ["mcdonalds", "pizza", "kfc", "burger"],
    "Transporte": ["uber", "taxi", "gasolina", "bus"],
    "Entretenimiento": ["netflix", "spotify", "cine"],
    "Compras": ["amazon", "mercadolibre", "exito"],
    "Servicios": ["movistar", "claro", "internet"]
}

def categorizar(descripcion):
    descripcion = str(descripcion).lower()

    for categoria, palabras in categorias.items():
        for palabra in palabras:
            if palabra in descripcion:
                return categoria

    return "Otros"

archivo = st.file_uploader(
    "📂 Sube un archivo CSV",
    type=["csv"]
)

if archivo:

    df = pd.read_csv(archivo)

    df["fecha"] = pd.to_datetime(df["fecha"])
    df["categoria"] = df["descripcion"].apply(categorizar)
    df["mes"] = df["fecha"].dt.strftime("%Y-%m")

    st.sidebar.header("Filtros")

    categoria = st.sidebar.selectbox(
        "Categoría",
        ["Todas"] + list(df["categoria"].unique())
    )

    if categoria != "Todas":
        df = df[df["categoria"] == categoria]

    total = abs(df["monto"].sum())
    promedio = abs(df["monto"].mean())

    col1, col2, col3 = st.columns(3)

    col1.metric("💸 Total Gastado", f"${total:,.0f}")
    col2.metric("🧾 Transacciones", len(df))
    col3.metric("📊 Promedio", f"${promedio:,.0f}")

    st.divider()

    st.subheader("📋 Movimientos")
    st.dataframe(df, use_container_width=True)

    col4, col5 = st.columns(2)

    with col4:

        st.subheader("🥧 Gastos por Categoría")

        gastos_categoria = (
            df.groupby("categoria")["monto"]
            .sum()
            .abs()
        )

        fig, ax = plt.subplots()

        ax.pie(
            gastos_categoria,
            labels=gastos_categoria.index,
            autopct="%1.1f%%"
        )

        st.pyplot(fig)

    with col5:

        st.subheader("📈 Evolución Mensual")

        gastos_mes = (
            df.groupby("mes")["monto"]
            .sum()
            .abs()
        )

        fig2, ax2 = plt.subplots()

        ax2.plot(
            gastos_mes.index,
            gastos_mes.values,
            marker="o"
        )

        ax2.set_xlabel("Mes")
        ax2.set_ylabel("Gastos")

        st.pyplot(fig2)

    st.divider()

    st.subheader("🏆 Top 5 Comercios")

    top5 = (
        df.groupby("descripcion")["monto"]
        .sum()
        .abs()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    st.dataframe(top5, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Descargar Reporte CSV",
        csv,
        "reporte_gastos.csv",
        "text/csv"
    )

else:

    st.info("📂 Sube un archivo CSV para comenzar")