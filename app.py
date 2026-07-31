import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# Configuración de la página con estilo formal y corporativo
st.set_page_config(
    page_title="Gestión de Almacén de Refacciones", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Archivos de base de datos simulada
DB_FILE = "inventario_refacciones.json"
HISTORIAL_FILE = "historial_movimientos.json"

# Inicializar datos cargados directamente desde tu archivo de Excel
if not os.path.exists(DB_FILE):
    datos_excel = {
        "RC-BLN-016": {
            "nombre": "Bloque Largo Negro 1x6",
            "descripcion": "Bloque alargado de una sola fila de pivotes; se usa para construir los tramos rectos del casco estructural.",
            "categoria": "Repuestos comunes",
            "cantidad": 5,
            "unidad": "Pza",
            "ubicacion": "1-1-1-1",
            "foto": "https://images.brickset.com/parts/images/300926.jpg"
        },
        "RC-BRN-024": {
            "nombre": "Bloque Rectangular Negro 2x4",
            "descripcion": "El ladrillo clásico y robusto de doble fila; ideal para el volumen interior y soporte estructural.",
            "categoria": "Repuestos comunes",
            "cantidad": 5,
            "unidad": "Pza",
            "ubicacion": "1-1-1-2",
            "foto": "https://images.brickset.com/parts/images/300126.jpg"
        },
        "RC-BLN-018": {
            "nombre": "Bloque Largo Negro 1x8",
            "descripcion": "Uno de los bloques más largos de una hilera; clave para dar rigidez y unir grandes secciones.",
            "categoria": "Repuestos comunes",
            "cantidad": 3,
            "unidad": "Pza",
            "ubicacion": "1-1-1-3",
            "foto": "https://images.brickset.com/parts/images/300826.jpg"
        },
        "RC-BRR-028": {
            "nombre": "Bloque Rectangular Rojo 2x8",
            "descripcion": "Pieza de gran tamaño y doble fila; sirve como base sólida para armar la quilla y la zona inferior.",
            "categoria": "Repuestos comunes",
            "cantidad": 4,
            "unidad": "Pza",
            "ubicacion": "1-1-2-4",
            "foto": "https://images.brickset.com/parts/images/300721.jpg"
        },
        "RC-BCG-011": {
            "nombre": "Bloque Cuadrado Gris 1x1",
            "descripcion": "El cubo más pequeño en color gris; se usa para detalles mecánicos mínimos o rellenos.",
            "categoria": "Repuestos comunes",
            "cantidad": 5,
            "unidad": "Pza",
            "ubicacion": "1-1-2-5",
            "foto": "https://images.brickset.com/parts/images/300584.jpg"
        },
        "RFR-BCA-022": {
            "nombre": "Bloque Cuadrado Azul 2x2",
            "descripcion": "Bloque de soporte interno o pieza base para simular el fondo oceánico profundo.",
            "categoria": "Refacciones reparables",
            "cantidad": 4,
            "unidad": "Pza",
            "ubicacion": "4-9-1-74",
            "foto": "https://images.brickset.com/parts/images/300323.jpg"
        },
        "RFR-BRD-023": {
            "nombre": "Bloque Rectangular Dorado 2x3",
            "descripcion": "Bloque grueso de color oro metálico; ideal para moldear las hélices o detalles de lujo.",
            "categoria": "Refacciones reparables",
            "cantidad": 2,
            "unidad": "Pza",
            "ubicacion": "4-9-2-75",
            "foto": "https://images.brickset.com/parts/images/300228.jpg"
        },
        "EPP-JPT-023": {
            "nombre": "Gafas Protectoras Transparentes",
            "descripcion": "EPP de policarbonato; protege la vista contra partículas o accidentes durante el manejo de materiales.",
            "categoria": "Equipos de protección personal",
            "cantidad": 3,
            "unidad": "Pza",
            "ubicacion": "4-9-3-78",
            "foto": "https://images.brickset.com/parts/images/381301.jpg"
        },
        "EPP-CPA-005": {
            "nombre": "Casco Protección Amarillo",
            "descripcion": "Equipo de seguridad industrial para proteger la cabeza contra impactos en el área de trabajo.",
            "categoria": "Equipos de protección personal",
            "cantidad": 4,
            "unidad": "Pza",
            "ubicacion": "4-9-3-79",
            "foto": "https://images.brickset.com/parts/images/383324.jpg"
        }
    }
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(datos_excel, f, indent=4, ensure_ascii=False)

if not os.path.exists(HISTORIAL_FILE):
    with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, indent=4, ensure_ascii=False)

# Funciones del sistema
def cargar_inventario():
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_inventario(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def registrar_movimiento(sku, tipo, cantidad):
    with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
        historial = json.load(f)
    nuevo_movimiento = {
        "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "SKU": sku,
        "Tipo": tipo,
        "Cantidad": cantidad
    }
    historial.append(nuevo_movimiento)
    with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
        json.dump(historial, f, indent=4, ensure_ascii=False)

def cargar_historial():
    with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

inventario = cargar_inventario()

CATEGORIAS = [
    "Repuestos específicos", "Repuestos comunes", "Repuestos estandarizados",
    "Equipos de protección personal", "Materiales de apoyo", "Herramientas", 
    "Refacciones reparables"
]

# --- BARRA LATERAL CORPORATIVA ---
st.sidebar.markdown("## 🏢 Panel de Control")
menu = st.sidebar.selectbox(
    "Seleccione un Módulo:",
    ["🔍 Consultar y Buscar", "📥 Entradas / Salidas", "➕ Registrar Artículo", "📊 Reportes y Gráficas"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🌐 Acceso Remoto Global")

# Entrada para el enlace de Ngrok
url_global = st.sidebar.text_input(
    "Pegar enlace de Ngrok aquí:", 
    placeholder="https://xxxx-xx-xx.ngrok-free.app"
).strip()

if url_global:
    st.sidebar.caption("Escanea este QR desde cualquier celular (con datos o cualquier Wi-Fi):")
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={url_global}"
    st.sidebar.image(qr_url, width=150)
else:
    st.sidebar.warning("Pega tu enlace de Ngrok para activar el QR global.")

# --- ENCABEZADO PRINCIPAL ---
st.markdown("# 🏭 Sistema de Gestión de Almacén y Refacciones")
if url_global:
    st.markdown(f"**Estatus:** En línea (Global) | **Enlace:** `{url_global}`")
else:
    st.markdown("**Estatus:** Modo Local | Asigna un enlace Ngrok en el panel lateral para acceso externo.")
st.markdown("---")

# 1. MÓDULO: CONSULTAR Y BUSCAR
if menu == "🔍 Consultar y Buscar":
    st.subheader("🔍 Catálogo General de Refacciones")
    criterio = st.text_input("Buscador global (Filtra por Nombre, SKU o Descripción):").strip().lower()
    
    resultados = {s: info for s, info in inventario.items() if criterio in s.lower() or criterio in info["nombre"].lower() or criterio in info["descripcion"].lower()}

    if resultados:
        for sku, info in resultados.items():
            with st.expander(f"📦 SKU: {sku} — {info['nombre']} (Existencias: {info['cantidad']} {info['unidad']})", expanded=True):
                col1, col2, col3 = st.columns([1, 2, 2])
                with col1:
                    if info["foto"].startswith("http"):
                        st.image(info["foto"], width=120)
                    else:
                        st.warning("Sin imagen disponible")
                with col2:
                    st.markdown("**Especificaciones Técnicas**")
                    st.write(f"**Descripción:** {info['descripcion']}")
                    st.write(f"**Clasificación:** `{info['categoria']}`")
                with col3:
                    st.markdown("**Control de Inventario**")
                    st.metric(label="Cantidad Disponible", value=f"{info['cantidad']} {info['unidad']}")
                    st.success(f"📍 **Ubicación Física:** {info['ubicacion']}")
    else:
        st.info("No se encontraron registros bajo ese criterio de búsqueda.")

# 2. MÓDULO: ENTRADAS / SALIDAS
elif menu == "📥 Entradas / Salidas":
    st.subheader("📥 Registro de Movimientos en Bodega")
    sku_sel = st.selectbox("Seleccione el artículo a modificar:", list(inventario.keys()), format_func=lambda x: f"{x} - {inventario[x]['nombre']}")
    info_item = inventario[sku_sel]
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.metric(label="Stock Físico Actual", value=f"{info_item['cantidad']} {info_item['unidad']}")
    with col_c2:
        st.info(f"📍 **Celda de almacenamiento:** {info_item['ubicacion']}")
        
    st.markdown("---")
    tipo_mov = st.radio("Tipo de movimiento logístico:", ["Entrada de Material (Abastecimiento)", "Salida de Material (Despacho)"])
    cantidad_mov = st.number_input("Cantidad de unidades:", min_value=1, step=1)
    
    if st.button("Confirmar y Guardar Operación"):
        if "Entrada" in tipo_mov:
            inventario[sku_sel]["cantidad"] += cantidad_mov
            guardar_inventario(inventario)
            registrar_movimiento(sku_sel, "Entrada", cantidad_mov)
            st.success(f"✓ Éxito: Se ingresaron {cantidad_mov} unidades al registro.")
            st.rerun()
        else:
            if cantidad_mov > info_item["cantidad"]:
                st.error("❌ Error: Stock insuficiente en almacén para completar esta salida.")
            else:
                inventario[sku_sel]["cantidad"] -= cantidad_mov
                guardar_inventario(inventario)
                registrar_movimiento(sku_sel, "Salida", cantidad_mov)
                st.success(f"✓ Éxito: Se retiraron {cantidad_mov} unidades de bodega.")
                st.rerun()

# 3. MÓDULO: REGISTRAR ARTÍCULO
elif menu == "➕ Registrar Artículo":
    st.subheader("➕ Registro Individual de Nuevos Componentes")
    
    col_sku1, col_sku2 = st.columns(2)
    with col_sku1:
        cat_sel = st.selectbox("Clasificación del material (Para Reportes):", CATEGORIAS)
    
    with col_sku2:
        sku_final = st.text_input("Escriba el SKU Manualmente (Ejemplo: RC-BLN-016):", value="").strip().upper()
    
    st.markdown("---")
    
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        nombre = st.text_input("Nombre técnico del componente:")
        descripcion = st.text_area("Descripción operativa:")
        unidad = st.selectbox("Unidad de medida:", ["Pza", "Paquetes", "Kits", "Cajas"])
        cantidad_ini = st.number_input("Inventario Inicial Físico:", min_value=0, step=1)
    
    with col_f2:
        st.write("**Localización Estandarizada Libre**")
        
        pasillo = st.text_input("Pasillo:", value="", placeholder="Ej. A1 o 4").strip()
        estante = st.text_input("Estante:", value="", placeholder="Ej. B3 o 9").strip()
        nivel = st.text_input("Nivel (Altura):", value="", placeholder="Ej. N2 o 1").strip()
        contenedor = st.text_input("Contenedor / Caja (Cualquier número):", value="", placeholder="Ej. 125 o C4").strip()
        
        ubicacion_final = f"{pasillo if pasillo else '?'}-{estante if estante else '?'}-{nivel if nivel else '?'}-{contenedor if contenedor else '?'}"
        st.info(f"Código de Ubicación Estructurado: {ubicacion_final}")
        foto_url = st.text_input("URL de la Imagen de referencia (Opcional):", value="https://images.brickset.com/parts/images/300121.jpg")

    if st.button("Guardar en el Catálogo Oficial"):
        if not sku_final:
            st.error("❌ El campo de SKU es mandatorio. No puede quedar vacío.")
        elif not nombre.strip():
            st.error("❌ El nombre de la pieza es mandatorio para dar el alta.")
        elif not pasillo or not estante or not nivel or not contenedor:
            st.error("❌ Todos los campos de localización (Pasillo, Estante, Nivel y Contenedor) deben completarse manualmente.")
        elif sku_final in inventario:
            st.error(f"❌ El SKU `{sku_final}` ya existe en el sistema. Escriba un código diferente.")
        else:
            inventario[sku_final] = {
                "nombre": nombre,
                "descripcion": descripcion,
                "categoria": cat_sel,
                "cantidad": cantidad_ini,
                "unidad": unidad,
                "ubicacion": ubicacion_final,
                "foto": foto_url
            }
            guardar_inventario(inventario)
            registrar_movimiento(sku_final, "Alta de Producto", cantidad_ini)
            st.success(f"✓ Artículo registrado con éxito bajo el SKU manual: {sku_final}")
            st.rerun()

# 4. MÓDULO: REPORTES Y GRÁFICAS
elif menu == "📊 Reportes y Gráficas":
    st.subheader("📊 Métricas de Rendimiento y Reportes de Auditoría")
    
    df_inv = pd.DataFrame.from_dict(inventario, orient='index').reset_index().rename(columns={'index': 'SKU'})
    
    if not df_inv.empty:
        df_inv['cantidad'] = df_inv['cantidad'].astype(int)
        st.markdown("### 📈 Volumen de Stock Total Acumulado por Categoría")
        df_agrupado = df_inv.groupby('categoria')['cantidad'].sum().reset_index()
        st.bar_chart(data=df_agrupado, x='categoria', y='cantidad', use_container_width=True)
    
    st.markdown("---")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 Inventario General", 
        "🗂️ Filtrado por Categoría", 
        "⚠️ Existencias Mínimas", 
        "🔄 Historial Auditores (Kardex)"
    ])
    
    with tab1:
        st.markdown("#### Balance General Consolidado")
        st.dataframe(df_inv[['SKU', 'nombre', 'categoria', 'cantidad', 'unidad', 'ubicacion']], use_container_width=True)
        
    with tab2:
        st.markdown("#### Análisis Sectorizado")
        cat_filtro = st.selectbox("Seleccione la categoría a desplegar:", CATEGORIAS)
        df_filtrado = df_inv[df_inv['categoria'] == cat_filtro]
        st.dataframe(df_filtrado[['SKU', 'nombre', 'cantidad', 'unidad', 'ubicacion']], use_container_width=True)
        
    with tab3:
        st.markdown("#### ⚠️ Reporte Crítico de Desabasto (Menos de 5 unidades)")
        df_bajas = df_inv[df_inv['cantidad'] < 5]
        if not df_bajas.empty:
            st.warning(f"Alerta: Se detectaron {len(df_bajas)} artículos operando por debajo del stock de seguridad.")
            st.dataframe(df_bajas[['SKU', 'nombre', 'categoria', 'cantidad', 'unidad', 'ubicacion']], use_container_width=True)
        else:
            st.success("Niveles estables. Ninguna refacción se encuentra en estado crítico.")
            
    with tab4:
        st.markdown("#### Auditoría de Operaciones Registradas")
        historial = cargar_historial()
        if historial:
            st.dataframe(pd.DataFrame(historial), use_container_width=True)
        else:
            st.info("No se han registrado movimientos logísticos todavía.")