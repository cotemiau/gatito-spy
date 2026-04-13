import os
import pandas as pd
import streamlit as st
from scraper import scrape_jobs

st.set_page_config(
    page_title="JobSpy Chile",
    page_icon="💼",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    max-width: 1200px;
    padding-top: 1.2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8fbff 0%, #eef5ff 100%);
    border-right: 1px solid #dbe7ff;
}

.hero {
    background: linear-gradient(135deg, #1d4ed8, #38bdf8);
    border-radius: 24px;
    padding: 28px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.10);
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    margin: 0;
    line-height: 1.1;
}

.hero-subtitle {
    font-size: 18px;
    margin-top: 10px;
    opacity: 0.98;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
    text-align: center;
    border: 1px solid #e9eef7;
    transition: 0.2s;
}

.metric-card:hover {
    transform: translateY(-3px);
}

.metric-title {
    font-size: 16px;
    color: #64748b;
    font-weight: 600;
    margin-bottom: 8px;
}

.metric-value {
    font-size: 40px;
    font-weight: 800;
    color: #0f172a;
    line-height: 1;
}

.search-box {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
    border: 1px solid #e9eef7;
    margin-bottom: 18px;
}

.offer-card {
    background: white;
    padding: 20px;
    border-radius: 18px;
    margin-bottom: 14px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.08);
    border: 1px solid #e9eef7;
    transition: 0.2s ease;
}

.offer-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 26px rgba(0,0,0,0.12);
}

.offer-title {
    font-size: 22px;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 10px;
}

.offer-meta {
    font-size: 14px;
    color: #475569;
    margin-bottom: 6px;
}

.badge-row {
    margin-top: 12px;
}

.badge {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    margin-right: 8px;
    margin-bottom: 8px;
}

.badge-blue {
    background: #e0f2fe;
    color: #075985;
}

.badge-green {
    background: #dcfce7;
    color: #166534;
}

.badge-purple {
    background: #ede9fe;
    color: #5b21b6;
}

.section-title {
    font-size: 28px;
    font-weight: 800;
    color: #0f172a;
    margin-top: 8px;
    margin-bottom: 8px;
}

.section-sub {
    color: #64748b;
    margin-bottom: 16px;
}

.footer-note {
    color: #64748b;
    font-size: 13px;
    margin-top: 14px;
}

img {
    transition: 0.3s;
}

img:hover {
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("⚙️ Panel")

    actualizar = st.button("🔄 Actualizar ofertas", use_container_width=True)

    max_ofertas = st.slider(
        "Cantidad de ofertas",
        min_value=6,
        max_value=24,
        value=12,
        step=2
    )

    mostrar_tabla = st.checkbox("📋 Mostrar tabla completa", value=False)

if actualizar:
    with st.spinner("Actualizando ofertas..."):
        scrape_jobs(max_ofertas)
    st.success("Ofertas actualizadas correctamente")

if os.path.exists("data/jobs.csv"):
    df = pd.read_csv("data/jobs.csv").fillna("")
else:
    df = pd.DataFrame(columns=[
        "Título", "Empresa", "Ciudad", "Fecha",
        "Categoría", "Salario", "Tipo", "Link"
    ])

col_logo, col_texto = st.columns([1.3, 4.7])
st.markdown("<br>", unsafe_allow_html=True)

with col_logo:
    if os.path.exists("assets/logo.png"):
        st.image("assets/logo.png", width=160)
    else:
        st.markdown("# 💼")

with col_texto:
    st.markdown("""
    <div class="hero">
        <div class="hero-title">JobSpy Chile</div>
        <div class="hero-subtitle">
            Tu gatito inteligente que analiza y encuentra oportunidades laborales en Chile.
        </div>
    </div>
    """, unsafe_allow_html=True)

ciudades_unicas = df["Ciudad"].replace("", pd.NA).dropna().nunique() if not df.empty else 0
categorias_unicas = df["Categoría"].replace("", pd.NA).dropna().nunique() if not df.empty else 0

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">📌 Ofertas cargadas</div>
        <div class="metric-value">{len(df)}</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">🏙️ Ciudades</div>
        <div class="metric-value">{ciudades_unicas}</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">🗂️ Categorías</div>
        <div class="metric-value">{categorias_unicas}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">🔎 Buscar ofertas</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Filtra por palabra, ciudad o categoría.</div>', unsafe_allow_html=True)

st.markdown('<div class="search-box">', unsafe_allow_html=True)

f1, f2, f3 = st.columns(3)

with f1:
    texto = st.text_input("Cargo, palabra clave o empresa")

with f2:
    ciudades = ["Todas"] + sorted(
        [x for x in df["Ciudad"].dropna().unique().tolist() if str(x).strip() != ""]
    )
    ciudad = st.selectbox("Ciudad", ciudades)

with f3:
    categorias = ["Todas"] + sorted(
        [x for x in df["Categoría"].dropna().unique().tolist() if str(x).strip() != ""]
    )
    categoria = st.selectbox("Categoría", categorias)

st.markdown('</div>', unsafe_allow_html=True)

df_filtrado = df.copy()

if texto.strip():
    mascara = (
        df_filtrado["Título"].astype(str).str.contains(texto, case=False, na=False) |
        df_filtrado["Empresa"].astype(str).str.contains(texto, case=False, na=False) |
        df_filtrado["Ciudad"].astype(str).str.contains(texto, case=False, na=False) |
        df_filtrado["Categoría"].astype(str).str.contains(texto, case=False, na=False)
    )
    df_filtrado = df_filtrado[mascara]

if ciudad != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Ciudad"] == ciudad]

if categoria != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Categoría"] == categoria]

if "Fecha" in df_filtrado.columns and not df_filtrado.empty:
    df_filtrado = df_filtrado.sort_values(by="Fecha", ascending=False)

b1, b2, b3 = st.columns(3)

with b1:
    csv_bytes = df_filtrado.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "📥 Descargar CSV",
        data=csv_bytes,
        file_name="jobspy_chile.csv",
        mime="text/csv",
        use_container_width=True
    )

with b2:
    if st.button("🧹 Limpiar filtros", use_container_width=True):
        st.rerun()

with b3:
    st.markdown(f"""
    <div style='font-size:18px; color:#64748b;'>Resultados encontrados</div>
    <div style='font-size:40px; font-weight:800; color:#0f172a;'>{len(df_filtrado)}</div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.markdown('<div class="section-title">📊 Análisis rápido</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Resumen visual por ciudad y categoría.</div>', unsafe_allow_html=True)

g1, g2 = st.columns(2)

with g1:
    if not df.empty and "Ciudad" in df.columns:
        conteo_ciudad = df["Ciudad"].replace("", "No informada").value_counts().head(5)
        st.bar_chart(conteo_ciudad)

with g2:
    if not df.empty and "Categoría" in df.columns:
        conteo_categoria = df["Categoría"].replace("", "No informada").value_counts().head(5)
        st.bar_chart(conteo_categoria)

st.markdown("---")

st.markdown('<div class="section-title">💼 Ofertas destacadas</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Cada tarjeta muestra la información principal de cada oferta.</div>', unsafe_allow_html=True)

if df_filtrado.empty:
    st.info("No encontré resultados con esos filtros.")
else:
    for i, fila in df_filtrado.iterrows():
        titulo = fila["Título"] if fila["Título"] else "Sin título"
        empresa = fila["Empresa"] if fila["Empresa"] else "No informada"
        ciudad_txt = fila["Ciudad"] if fila["Ciudad"] else "No informada"
        fecha = fila["Fecha"] if fila["Fecha"] else "No informada"
        categoria_txt = fila["Categoría"] if fila["Categoría"] else "No informada"
        salario = fila["Salario"] if fila["Salario"] else "No informado"
        tipo = fila["Tipo"] if fila["Tipo"] else "No informado"
        link = fila["Link"] if fila["Link"] else "#"

        st.markdown(f"""
        <div class="offer-card">
            <div class="offer-title">{titulo}</div>
            <div class="offer-meta"><b>🏢 Empresa:</b> {empresa}</div>
            <div class="offer-meta"><b>🏙️ Ciudad:</b> {ciudad_txt}</div>
            <div class="offer-meta"><b>📅 Fecha:</b> {fecha}</div>
            <div class="badge-row">
                <span class="badge badge-blue">🗂️ {categoria_txt}</span>
                <span class="badge badge-green">💰 {salario}</span>
                <span class="badge badge-purple">⏰ {tipo}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if link != "#":
            c1, c2 = st.columns(2)
            with c1:
                st.link_button(
                    "🔗 Ver oferta",
                    link,
                    key=f"ver_{i}",
                    use_container_width=True
                )
            with c2:
                st.link_button(
                    "📄 Abrir enlace",
                    link,
                    key=f"abrir_{i}",
                    use_container_width=True
                )

if mostrar_tabla:
    with st.expander("📋 Ver tabla completa", expanded=True):
        st.dataframe(df_filtrado, use_container_width=True)

st.markdown(
    '<div class="footer-note">Portal de demostración de scraping y visualización de empleos en Chile.</div>',
    unsafe_allow_html=True
)