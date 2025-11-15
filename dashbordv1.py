import streamlit as st

st.set_page_config(page_title="Panel CDMX Metro", layout="wide")

# ---------- estilos ----------
st.markdown("""
<style>
/* contenedor base */
body, .main {background: radial-gradient(1200px 600px at 50% -100px, #0e2239 0%, #091423 40%, #07101b 100%);}

/* tabs superiores estilo "segmented" */
.stTabs [data-baseweb="tab-list"] { gap: 10px; }
.stTabs [data-baseweb="tab"] {
  background: #f4f0ec10; border: 1px solid #f4f0ec30;
  padding: 10px 18px; border-radius: 999px; color: #f2f2f2;
}
.stTabs [aria-selected="true"]{
  background: linear-gradient(180deg,#f7a16a,#d8773b);
  color:#0b0f19; font-weight: 700; border: none;
}

/* card secciones */
.card {
  border: 1px solid #FFFFFF33; border-radius: 18px; padding: 18px;
  background: #ffffff0a; backdrop-filter: blur(2px);
}

/* botón estilo “bloque” */
.block-btn {
  display:block; width:100%; padding:16px 14px; margin:10px 0;
  border-radius: 14px; border: 1px solid #ffffff30;
  background: linear-gradient(180deg,#f6a367,#e38347 40%, #c86a2c 100%);
  color:#0c0f16; font-weight: 800; letter-spacing:.5px; text-transform:uppercase;
  text-align:center; box-shadow: 0 6px 16px #00000055;
}
.block-btn:hover { filter: brightness(1.05); }

/* cinta inferior */
.ribbon {
  margin-top: 14px;
  background: linear-gradient(180deg,#f6a367,#e38347);
  color:#0c0f16; text-align:center; padding:14px; border-radius: 16px; font-weight:800;
  box-shadow: 0 8px 24px #00000055;
}

/* marco de las dos imágenes */
.img-frame {
  border:1px solid #ffffff33; border-radius:16px; padding:10px; background:#00000022;
}
</style>
""", unsafe_allow_html=True)

# ---------- tabs de navegación (placeholder para otras secciones) ----------
tabs = st.tabs(["Usuario", "Administrador", "Seguridad Pública", "Rutas Metro", "Ayuda"])

# ============================ ADMINISTRADOR ============================
with tabs[1]:
    st.markdown("### Área de **Administrador**")

    # fila de bloques: menú lateral izquierdo (vertical), grid central, grid derecho
    left, mid, right = st.columns([1.1, 1.6, 1.1], gap="large")

    # ---------- bloque lateral: menú vertical ----------
    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Overview</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Ingesta y Validación</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Monitoreo</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Usuarios y Permisos</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Datos / ETL</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Catálogo</a>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- bloque central: rejilla de acciones + dos imágenes ----------
    with mid:
        # primera fila de botones
        c1, c2, c3, c4, c5 = st.columns(5, gap="small")
        for col, label in zip([c1,c2,c3,c4,c5], ["Overview", "Carga", "Limpieza", "Mapa", "Estaciones"]):
            with col:
                st.markdown(f'<a class="block-btn">{label}</a>', unsafe_allow_html=True)

        # segunda fila intermedia
        m1, m2, m3, m4 = st.columns(4, gap="small")
        for col, label in zip([m1,m2,m3,m4], ["Pipeline", "Modelo", "Accesos", "Logs"]):
            with col:
                st.markdown(f'<a class="block-btn">{label}</a>', unsafe_allow_html=True)

        st.write("")  # espacio

        # dos imágenes centradas (pon tus rutas reales)
        img_col1, img_col2 = st.columns(2, gap="large")
        with img_col1:
            st.markdown('<div class="img-frame">', unsafe_allow_html=True)
            st.image(
                "https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Mapa_%C3%8Dndice_delitos_CDMX.png/480px-Mapa_%C3%8Dndice_delitos_CDMX.png",
                caption="Conteo de robos en alrededores de estaciones (mock)",
                use_column_width=True
            )
            st.markdown('</div>', unsafe_allow_html=True)
        with img_col2:
            st.markdown('<div class="img-frame">', unsafe_allow_html=True)
            st.image(
                "https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Mapa_Metro_CDMX.svg/640px-Mapa_Metro_CDMX.svg.png",
                caption="Red del Metro (referencia)",
                use_column_width=True
            )
            st.markdown('</div>', unsafe_allow_html=True)

    # ---------- bloque derecho: menú vertical corto ----------
    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Carga</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Limpieza</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Mapa</a>', unsafe_allow_html=True)
        st.markdown('<a class="block-btn">Estaciones</a>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- cinta inferior ----------
    st.markdown('<div class="ribbon">Área exclusiva Administrador</div>', unsafe_allow_html=True)

    # opcional: feedback del botón seleccionado (routing simple)
    st.divider()
    st.caption("Tip: conecta cada botón a una página o estado. Ejemplo rápido:")
    cols = st.columns(5)
    if cols[0].button("→ Ir a Pipeline"):
        st.session_state["screen"] = "pipeline"
    if st.session_state.get("screen") == "pipeline":
        st.info("Placeholder: aquí renderizarías la página **Pipeline** (tabs, KPIs, pasos del ETL, etc.).")

# ======================= FIN ADMINISTRADOR =======================

# (opcional) ejemplo de otras pestañas:
with tabs[0]:
    st.write("Vista de Usuario (placeholder).")
with tabs[2]:
    st.write("Seguridad Pública (placeholder).")
with tabs[3]:
    st.write("Rutas Metro (placeholder).")
with tabs[4]:
    st.write("Ayuda (FAQ, documentación).")
