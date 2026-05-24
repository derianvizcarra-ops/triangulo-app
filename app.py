import streamlit as st
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# --- 1. LÓGICA DE CLASES (POO) ---
class Triangulo:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def calcular_perimetro(self):
        return self.a + self.b + self.c

    def calcular_area(self):
        s = self.calcular_perimetro() / 2
        radicando = s * (s - self.a) * (s - self.b) * (s - self.c)
        if radicando <= 0:
            return 0
        return math.sqrt(radicando)

# --- 2. FUNCIÓN DE DIBUJO ---
def dibujar_triangulo(a, b, c, modo, base_val=None, altura_val=None):
    # Coordenadas analíticas
    x = (c**2 + b**2 - a**2) / (2 * c)
    y_cuadrado = b**2 - x**2
    y = math.sqrt(y_cuadrado) if y_cuadrado > 0 else 0

    puntos = [[0, 0], [c, 0], [x, y]]

    fig, ax = plt.subplots(figsize=(5, 3))
    triangulo = Polygon(puntos, closed=True, facecolor='#34495E', edgecolor='#F1C40F', linewidth=2)
    ax.add_patch(triangulo)

    # Etiquetas
    if modo == "Opción 1":
        ax.plot([x, x], [0, y], color='white', linestyle='--', linewidth=1.5)
        ax.text(x + c*0.02, y/2, f"h={altura_val}", color="white", fontsize=10, fontweight='bold')
        ax.text(c/2, -y*0.1, f"b={base_val}", color="white", fontsize=10, fontweight='bold')
    else:
        ax.text(c/2, -y*0.1, f"c={c}", color="white", fontsize=10, fontweight='bold')
        ax.text((c+x)/2 + c*0.02, y/2, f"a={a}", color="white", fontsize=10, fontweight='bold')
        ax.text(x/2 - c*0.05, y/2, f"b={b}", color="white", fontsize=10, fontweight='bold')

    # Configuración del gráfico para que parezca una pizarra
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor('#1B2631')
    
    # Ajustar límites dinámicamente
    min_x = min(p[0] for p in puntos)
    max_x = max(p[0] for p in puntos)
    ax.set_xlim(min_x - c*0.1, max_x + c*0.1)
    ax.set_ylim(-y*0.2, y + y*0.2)

    return fig

# --- 3. INTERFAZ EN STREAMLIT ---
# Configuración inicial de la página
st.set_page_config(page_title="Análisis de Triángulos", page_icon="📐", layout="centered")

st.markdown("<h2 style='text-align: center; color: #3498DB;'>Geometría: Análisis de Triángulos</h2>", unsafe_allow_html=True)

# Contenedor de opciones
modo = st.radio("Seleccione el método de cálculo:", ["Opción 1: Base y Altura", "Opción 2: Analizar 3 Lados"])

st.divider()

if modo == "Opción 1: Base y Altura":
    col1, col2 = st.columns(2)
    with col1:
        base = st.number_input("Base:", min_value=0.0, step=1.0)
    with col2:
        altura = st.number_input("Altura:", min_value=0.0, step=1.0)
        
    if st.button("Procesar Triángulo", type="primary", use_container_width=True):
        if base > 0 and altura > 0:
            lado_igual = math.sqrt((base / 2)**2 + altura**2)
            mi_triangulo = Triangulo(lado_igual, lado_igual, base)
            
            st.success(f"**Área:** {mi_triangulo.calcular_area():.2f} | **Perímetro:** {mi_triangulo.calcular_perimetro():.2f}")
            fig = dibujar_triangulo(lado_igual, lado_igual, base, "Opción 1", base_val=base, altura_val=altura)
            st.pyplot(fig)
        else:
            st.error("Ingrese valores mayores a cero.")

elif modo == "Opción 2: Analizar 3 Lados":
    col1, col2, col3 = st.columns(3)
    with col1:
        a = st.number_input("Lado a:", min_value=0.0, step=1.0)
    with col2:
        b = st.number_input("Lado b:", min_value=0.0, step=1.0)
    with col3:
        c = st.number_input("Lado c:", min_value=0.0, step=1.0)
        
    if st.button("Procesar Triángulo", type="primary", use_container_width=True):
        if a > 0 and b > 0 and c > 0:
            if (a + b > c) and (a + c > b) and (b + c > a):
                mi_triangulo = Triangulo(a, b, c)
                st.success(f"**Área:** {mi_triangulo.calcular_area():.2f} | **Perímetro:** {mi_triangulo.calcular_perimetro():.2f}")
                fig = dibujar_triangulo(a, b, c, "Opción 2")
                st.pyplot(fig)
            else:
                st.error("El triángulo con esas medidas NO EXISTE (No cumple desigualdad triangular).")
        else:
            st.error("Ingrese valores mayores a cero.")

st.markdown("<p style='text-align: center; color: gray; font-style: italic; margin-top: 50px;'>Derian Vizcarra</p>", unsafe_allow_html=True)