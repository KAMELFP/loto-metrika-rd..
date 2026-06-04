app.py
        return True
    except Exception:
        return False
# =====================================================================# 馃枼锔€ CAPA 3: INTERFAZ M脫VIL (Streamlit UI)# =====================================================================
st.set_page_config(page_title="LotoMetrika RD", page_icon="馃搳", layout="centered")sheet = conectar_google_sheets()core = LotoMetrikaCore()
st.markdown("<h2 style='text-align: center; color: #1E88E5;'>馃搳 LotoMetrika RD</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'><b>S煤per Pal茅 Optimizer v2.2 (Single-File Cloud Deploy)</b></p>", unsafe_allow_html=True)
if not sheet:
    st.warning("鈿狅笍 **Modo Local Activo.** Agrega tus credenciales en los Secrets de Streamlit Cloud.")
st.sidebar.header("鈿欙笍 Ajustes de Filtros")combinacion_loterias = st.sidebar.selectbox(
    "Corredor Dominicano Activo:",
    ["NACIONAL (Gana M谩s + Nacional Noche)", "REAL (Real Tarde + Loteka Noche)"]
)
st.sidebar.subheader("馃搲 Rango de la Suma (Gauss)")sum_min = st.sidebar.slider("Suma M铆nima:", min_value=10, max_value=80, value=30, step=5)sum_max = st.sidebar.slider("Suma M谩xima:", min_value=90, max_value=190, value=150, step=5)
presupuesto = 100
st.sidebar.metric(label="Presupuesto Pr谩ctica Fijo", value=f"RD$ {presupuesto}")
st.subheader("馃幆 Combinaciones Recomendadas")
if "NACIONAL" in combinacion_loterias:
    pool_tarde, _ = core.get_frequencies("NACIONAL", "TARDE")
    pool_noche, _ = core.get_frequencies("NACIONAL", "NOCHE")else:
    pool_tarde, _ = core.get_frequencies("REAL", "TARDE")
    pool_noche, _ = core.get_frequencies("LOTEKA", "NOCHE")
pales_sugeridos = core.generate_super_pale(pool_tarde, pool_noche, sum_min, sum_max)
if pales_sugeridos:
    monto_unidad = max(5, int(presupuesto / len(pales_sugeridos)))
    for idx, pale in enumerate(pales_sugeridos, 1):
        st.markdown(f"""<div style='background-color: #E3F2FD; padding: 20px; border-radius: 12px; margin-bottom: 12px; border-left: 6px solid #1E88E5;'><b style='color: #0D47A1; font-size: 14px;'>S脷PER PAL脡 #{idx}:</b><span style='font-size: 24px; font-weight: bold; margin-left: 15px; color: #1565C0;'>{pale[0]} 鉃€ {pale[1]}</span></div>""", unsafe_allow_html=True)
st.info(f"馃挵 **Distribuci贸n Sugerida:** Coloca **RD$ {monto_unidad}** a cada combinaci贸n.")
    st.markdown("---")
    st.subheader("馃摑 Bit谩cora de Registro Pr谩ctico")
    with st.form("registro_practica"):
        pale_seleccionado = st.selectbox("Selecciona combinaci贸n:", [f"{p[0]} 鉃€ {p[1]}" for p in pales_sugeridos])
        observacion = st.text_input("Nota o Comentario (Opcional):", placeholder="Ej: Simulaci贸n del martes")
        submit_btn = st.form_submit_button("馃捑 Guardar en Google Sheets")
        if submit_btn:
            if sheet:
                fecha_str = datetime.date.today().strftime("%Y-%m-%d")
                corredor_clean = "NACIONAL" if "NACIONAL" in combinacion_loterias else "REAL/LOTEKA"
                if guardar_simulacion(sheet, fecha_str, corredor_clean, pale_seleccionado, monto_unidad, observacion if observacion else "Sin notas"):
                    st.success("鉁€ Datos sincronizados correctamente en la nube.")
                else:
                    st.error("鉂€ Fallo en permisos de escritura.")
            else:
                st.error("鉂€ Funci贸n deshabilitada. Conexi贸n Cloud inactiva.")else:
    st.warning("鈿狅笍 Ajusta los deslizadores laterales. Filtros muy estrictos.")
st.markdown("---")
st.subheader("馃梽锔€ Historial del Libro Central (Cloud)")if sheet:
    df_historial = cargar_historial(sheet)
    if not df_historial.empty:
        for _, row in df_historial.iloc[::-1].iterrows():
            st.markdown(f"""<div style='background-color: #F5F5F5; padding: 12px; border-radius: 8px; margin-bottom: 8px; border-left: 4px solid #757575;'><small style='color: #616161;'>{row['fecha']} | {row['corredor']}</small><br><b>Jugada:</b> <code style='font-size:16px;'>{row['jugada']}</code> | <b>Monto:</b> RD$ {row['monto']}<br><small style='color: #757575;'><i>Nota: {row['nota']}</i></small></div>""", unsafe_allow_html=True)
        if st.button("馃棏锔€ Borrar Historial de la Nube"):
            if limpiar_historial(sheet): st.success("Historial vaciado.")
    else:
        st.caption("No existen registros previos almacenados.")else:
    st.caption("Inserta tus llaves criptogr谩ficas de Google en los Secrets.")
