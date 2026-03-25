import streamlit as st
import time

# ─── Configuración de página ───
st.set_page_config(
    page_title="Plataforma de Agentes IA — Genomma Lab",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS Custom ───
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #0a1628 0%, #1a365d 50%, #2563eb 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        color: white;
    }
    .main-header h1 {
        color: white !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
    }
    .main-header p {
        color: #94a3b8 !important;
        font-size: 1rem !important;
        margin: 0.5rem 0 0 0 !important;
    }

    .agent-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.2rem;
        margin-bottom: 0.8rem;
        transition: all 0.2s;
        cursor: pointer;
    }
    .agent-card:hover {
        border-color: #2563eb;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15);
    }
    .agent-card.active {
        border-color: #2563eb;
        background: #eff6ff;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15);
    }

    .status-badge {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    .status-ready { background: #dcfce7; color: #166534; }
    .status-progress { background: #fef3c7; color: #92400e; }
    .status-pending { background: #f1f5f9; color: #475569; }

    .pipeline-container {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    .output-container {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 2rem;
        min-height: 400px;
    }

    .metric-card {
        background: linear-gradient(135deg, #1e40af, #3b82f6);
        color: white;
        padding: 1.2rem;
        border-radius: 12px;
        text-align: center;
    }
    .metric-card h3 {
        color: white !important;
        font-size: 2rem !important;
        margin: 0 !important;
    }
    .metric-card p {
        color: #bfdbfe !important;
        font-size: 0.8rem !important;
        margin: 0.3rem 0 0 0 !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #1e40af, #2563eb) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 2rem !important;
        font-weight: 600 !important;
        width: 100% !important;
        font-size: 1rem !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1e3a8a, #1d4ed8) !important;
    }

    .typing-indicator {
        color: #2563eb;
        font-style: italic;
    }

    div[data-testid="stSidebar"] {
        background: #f8fafc;
    }

    .pipeline-step {
        display: inline-block;
        padding: 0.4rem 0.8rem;
        margin: 0.2rem;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 500;
    }
    .step-complete { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
    .step-current { background: #dbeafe; color: #1e40af; border: 1px solid #93c5fd; }
    .step-pending { background: #f1f5f9; color: #64748b; border: 1px solid #cbd5e1; }
</style>
""", unsafe_allow_html=True)

# ─── Datos de agentes ───
AGENTS = {
    "0_research": {
        "name": "Research",
        "icon": "🔍",
        "num": "0",
        "sub": "0A Estratégico · 0B Operativo · 0C E-commerce · 0D Interno",
        "desc": "Investigación profunda de marca, competencia, mercado y ads",
        "status": "ready",
        "time": "~8 min",
    },
    "1_estrategia": {
        "name": "Estrategia de Marca",
        "icon": "🎯",
        "num": "1",
        "sub": "Diagnóstico + propuestas estratégicas para directivos",
        "desc": "Analiza research y propone norte estratégico con opciones",
        "status": "ready",
        "time": "~5 min",
    },
    "2_brandbook": {
        "name": "Brand Book",
        "icon": "📖",
        "num": "2",
        "sub": "20 secciones: estrategia + identidad visual",
        "desc": "Genera o estructura el Brand Book completo de la marca",
        "status": "ready",
        "time": "~6 min",
    },
    "3_sitio_web": {
        "name": "Sitio Web de Marca",
        "icon": "🌐",
        "num": "3",
        "sub": "Estructura + copy + SEO para HubSpot",
        "desc": "Genera estructura completa del sitio web basado en brandbook",
        "status": "progress",
        "time": "~7 min",
    },
    "4_eretailers": {
        "name": "Assets E-retailers",
        "icon": "🛒",
        "num": "4",
        "sub": "Amazon · Mercado Libre · Walmart",
        "desc": "Listings, imágenes e infografías para marketplaces",
        "status": "ready",
        "time": "~5 min",
    },
    "5_plan_medios": {
        "name": "Plan de Medios",
        "icon": "📊",
        "num": "5",
        "sub": "Distribución de presupuesto por plataforma y semana",
        "desc": "Genera plan de inversión con reglas de distribución",
        "status": "ready",
        "time": "~4 min",
    },
    "6_campana": {
        "name": "Creación de Campaña",
        "icon": "✍️",
        "num": "6",
        "sub": "Copies · Imágenes · Videos",
        "desc": "Genera copies social/SEM, briefs de imagen y guiones de video",
        "status": "ready",
        "time": "~6 min",
    },
    "7_implementacion": {
        "name": "Implementación",
        "icon": "🚀",
        "num": "7",
        "sub": "Meta · Google · TikTok APIs",
        "desc": "Sube campañas directamente a plataformas publicitarias",
        "status": "pending",
        "time": "~3 min",
    },
    "8_data": {
        "name": "Captura de Data",
        "icon": "📈",
        "num": "8",
        "sub": "Métricas diarias automáticas",
        "desc": "Jala métricas de performance de todas las plataformas",
        "status": "pending",
        "time": "~2 min",
    },
    "9_optimizacion": {
        "name": "Optimización",
        "icon": "⚙️",
        "num": "9",
        "sub": "Análisis + recomendaciones + ejecución",
        "desc": "Analiza resultados y propone/ejecuta ajustes de campaña",
        "status": "pending",
        "time": "~4 min",
    },
    "10_radar": {
        "name": "Radar de Tendencias",
        "icon": "📡",
        "num": "10",
        "sub": "Monitoreo continuo en background",
        "desc": "Monitorea tendencias, formatos y estrategias de la industria",
        "status": "pending",
        "time": "Continuo",
    },
}

# ─── Outputs pre-cargados ───
OUTPUTS = {}

OUTPUTS["0_research"] = """## 🔍 Research — Bio Electro

### 0A — Research Estratégico
**Categoría:** Analgésicos OTC — Especializado en dolor de cabeza y migraña
**Mercado:** México, expansión LATAM

#### Competencia principal
| Marca | Posicionamiento | Diferenciador |
|-------|----------------|---------------|
| **Cafiaspirina Forte** (Bayer) | Analgésico con cafeína | Marca global, confianza farmacéutica |
| **Advil** (Pfizer) | Ibuprofeno, antiinflamatorio | "Advil actúa rápido" |
| **Aspirina** (Bayer) | El clásico, genérico | Precio, distribución masiva |
| **Flanax** | Naproxeno sódico | Dolor muscular + cabeza |

#### Oportunidades detectadas
1. **Ningún competidor se posiciona como "especialista en migraña"** — todos son analgésicos genéricos
2. **El claim de 15 minutos es único** en la categoría
3. **La fórmula triple acción es diferenciadora** vs competencia de ingrediente único
4. **Oportunidad en digital**: competidores tienen presencia digital débil en contenido educativo sobre migraña

---

### 0B — Research Operativo Digital
#### Análisis de ads de competencia (Meta Ad Library + TikTok)
- **Cafiaspirina**: 12 ads activos, enfoque en "fuerte contra el dolor", formato producto + texto
- **Advil**: 8 ads activos, lifestyle + humor, "vuelve a tu vida"
- **Flanax**: 5 ads activos, testimonial + producto

#### Formatos que funcionan en la categoría
1. **Antes/después** del dolor (mayor engagement)
2. **Situaciones cotidianas** interrumpidas por el dolor
3. **Datos duros** ("15 min", "3 activos") generan más clicks que promesas vagas
4. **UGC/testimonial** tiene 2.3x más engagement vs. contenido de marca producido

---

### 0C — Research E-commerce
#### Amazon MX
- **Bio Electro 24 tabs**: #3 en categoría "Dolor de cabeza", 4.5 estrellas, 1,200+ reviews
- **Keyword gap**: "migraña tratamiento rápido" tiene volumen alto y competencia baja
- **A+ Content**: competidores no lo usan bien — oportunidad de diferenciación visual

#### Mercado Libre MX
- Posición orgánica: Top 5 para "pastillas migraña"
- Oportunidad: mejorar imágenes infográficas del listing

---

### 0D — Research Interno
#### Campañas anteriores
- **Campaña "Mundo Reducido"** (2024): el dolor reduce tu mundo → Bio Electro te lo devuelve
- **Campaña "Camino Mujer"** (2025): enfoque género femenino, migraña hormonal
- **Hallazgo**: las campañas con dato duro ("15 min") performan 40% mejor que las emocionales puras

#### Sell-out
- **Tendencia**: crecimiento 8% YoY
- **Estacionalidad**: picos en Q1 (regreso a clases/trabajo) y Q4 (estrés fin de año)
- **Share**: #2 en dolor de cabeza OTC, #1 en migraña específica
"""

OUTPUTS["1_estrategia"] = """## 🎯 Estrategia de Marca — Bio Electro

### Diagnóstico: ¿Dónde está Bio Electro hoy?

| Dimensión | Estado actual |
|-----------|-------------|
| **Posicionamiento** | Especialista en migraña y dolor de cabeza — bien diferenciado |
| **Awareness** | Alto en México, medio en LATAM |
| **Share** | #2 dolor de cabeza OTC, #1 migraña específica |
| **Percepción** | "Rápido y efectivo" — pero algunos lo ven como "el de la cruda" (legado) |
| **Digital** | Presencia básica, oportunidad grande de crecimiento |
| **E-commerce** | Creciendo, listings optimizables |

---

### 3 Opciones Estratégicas para Directivos

#### Opción A — "Dueño de la Migraña" (Recomendada)
**Norte:** Consolidar a Bio Electro como LA marca de migraña en LATAM
- Separarse completamente de la percepción de analgésico genérico
- Contenido educativo sobre migraña (posicionarse como autoridad)
- Ampliar portafolio: Bio Electro Migraña Crónica, Bio Electro Preventivo
- **Inversión requerida:** Media | **Riesgo:** Bajo | **Impacto:** Alto

#### Opción B — "Rendimiento Sin Dolor"
**Norte:** Posicionar Bio Electro como la marca de gente productiva que no se detiene
- Target: profesionistas 25-40, high performers
- Asociación con productividad, no solo alivio
- Riesgo de perder foco en la especialización médica
- **Inversión requerida:** Alta | **Riesgo:** Medio | **Impacto:** Medio-Alto

#### Opción C — "Ciencia del Alivio Rápido"
**Norte:** Liderar con evidencia científica y respaldo médico
- Campañas con neurólogos, estudios clínicos
- Comparativas públicas vs competencia
- Posicionamiento premium dentro de OTC
- **Inversión requerida:** Alta | **Riesgo:** Medio | **Impacto:** Alto a largo plazo

---

### Recomendación
**Opción A** porque:
1. Ya tienen la ventaja competitiva (nadie más es "especialista en migraña")
2. Bajo riesgo — es reforzar lo que ya funciona
3. Alineado con tendencia de especialización en OTC
4. Permite crecimiento de portafolio natural

### Siguiente paso
Aprobar dirección estratégica → alimentar Brand Book → ejecutar campaña alineada
"""

OUTPUTS["2_brandbook"] = """## 📖 Brand Book — Bio Electro (Resumen ejecutivo)

### 01. Promesa de Marca
> Bio-Electro: la fórmula triple acción que alivia migraña y dolores fuertes de cabeza así de rápido.

### 02. Historia de Marca
Bio-Electro nació de una fórmula post-exceso, evolucionó eliminando lo innecesario y perfeccionando 3 activos para especializarse en dolor de cabeza y migraña.

### 03. Concepto Rector
**"Alivio que no espera"** — Cada minuto cuenta. Bio-Electro es el especialista, no un analgésico más.

### 04. Mensaje Transversal
El especialista en migraña y dolor de cabeza. Fórmula triple acción que actúa rápido porque fue diseñada específicamente para este dolor.

### 05. Territorio de Marca
Tres pilares: **Rapidez** (15 min) · **Especialización** (solo migraña/dolor de cabeza) · **Triple Acción** (3 activos sinérgicos)

### 06. Target
- **Core:** Adultos 25-45, H/M, NSE C/C+/B, ritmo activo, dolor recurrente
- **Ampliado:** 18-55, profesionistas con estrés, exposición a pantallas

### 07. Insight
"El dolor de cabeza no es solo molestia física: es una interrupción que afecta productividad y capacidad de estar presente."

### 08. Personalidad: EL HÉROE PRECISO
Héroe (decidido, confiable, resolutivo) + Experto (preciso, especializado, fundamentado)

### 09. Voz de Marca
✅ Directo, con datos, empático sin dramatismo
❌ No: lenguaje genérico, exageración, jerga médica

### 10. Uniqueness
- Triple acción en una tableta
- Alivio desde 15 minutos
- Especialista (no genérico)
- Fórmula sinérgica
- Recomendado por neurólogos

### 11. Slogan
**"BIO-ELECTRO, ASÍ DE RÁPIDO"**

### 12-13. Portafolio y Claims
4 SKUs: Clásico · Extra Fuerte · PM · Extra Fuerte Noche — cada uno con claims específicos

### 14-20. Identidad Visual
- **Colores:** Azul eléctrico + blanco + amarillo/dorado + negro
- **Tipografía:** Sans-serif moderna, bold headlines
- **Look & Feel:** Energía eléctrica, ingredientes científicos, personas activas en transición dolor→alivio

---
*Brand Book completo: 31 páginas con guías visuales detalladas*
"""

OUTPUTS["3_sitio_web"] = """## 🌐 Sitio Web — Bio Electro (bioelectro.lat)

### Estructura propuesta (7 páginas)

#### 1. HOME
**Hero:** "Así de rápido alivia migraña y dolores fuertes de cabeza"
- Video background: transición dolor → alivio
- CTA principal: "Conoce cómo funciona"
- Sección: 3 pilares (Rapidez · Especialización · Triple Acción)
- Sección: Portafolio de productos
- Sección: "¿Migraña o dolor de cabeza?" (educativo)
- Footer con legales y dónde comprar

#### 2. PRODUCTOS
- Grid de 4 SKUs con filtro
- Cada producto: imagen, claims, ingredientes, dosis, CTA "Comprar"
- Tabla comparativa de variantes

#### 3. ¿CÓMO FUNCIONA?
- Animación de triple acción sinérgica
- Timeline: "A los 15 minutos..."
- Infografía de ingredientes y su rol
- Respaldo: "Recomendado por neurólogos"

#### 4. MIGRAÑA VS DOLOR DE CABEZA
- Contenido SEO: diferencias, síntomas, cuándo consultar
- Quiz interactivo: "¿Es migraña o dolor de cabeza?"
- Tips de prevención
- **Keywords target:** "migraña síntomas", "dolor de cabeza tratamiento"

#### 5. DÓNDE COMPRAR
- Mapa de farmacias
- Links a Amazon MX, Mercado Libre, Walmart
- Link a Cornershop/Rappi

#### 6. PREGUNTAS FRECUENTES
- ¿Cada cuánto puedo tomarlo?
- ¿Puedo combinarlo con otros medicamentos?
- ¿Es seguro durante el embarazo?

#### 7. BLOG / CONTENIDO
- Artículos SEO sobre migraña, estrés, prevención
- Infografías descargables
- Video content

---
**SEO Meta:** "Bio Electro | Especialista en Migraña y Dolor de Cabeza | Alivio en 15 min"
**Stack sugerido:** HubSpot CMS (ya lo usa la agencia)
"""

OUTPUTS["4_eretailers"] = """## 🛒 Assets E-retailers — Bio Electro

### AMAZON MX — Listing Optimizado

#### Título (196 chars)
```
Bio Electro Migraña y Dolor de Cabeza, Alivio a partir de 10 Minutos, Triple Acción: Paracetamol 250mg + Ácido Acetilsalicílico 250mg + Cafeína 65mg, Tarro con 24 Tabletas
```

#### Bullet Points
1. **ALIVIO RÁPIDO A PARTIR DE 10 MINUTOS:** Fórmula de triple acción que comienza a aliviar el dolor a partir de los 10 minutos de su ingesta
2. **ESPECIALISTA EN MIGRAÑA Y DOLOR DE CABEZA:** No es un analgésico genérico — Bio Electro fue diseñado específicamente para cefalea tensional, migraña y jaqueca
3. **TRIPLE ACCIÓN SINÉRGICA:** Paracetamol 250mg (alivia) + Ácido Acetilsalicílico 250mg (desinflama) + Cafeína 65mg (potencia la acción de ambos activos)
4. **DOSIS SIMPLE Y CLARA:** 1 tableta cada 8 horas para dolor de cabeza. Para migraña: 2 tabletas cada 8 horas. Sin receta médica
5. **RECOMENDADO POR NEURÓLOGOS:** Marca con respaldo médico en el tratamiento de migraña y dolores fuertes de cabeza en México

#### Backend Keywords
```
migrana pastillas dolor cabeza tratamiento cefalea jaqueca analgesico rapido cafiaspirina advil aspirina dolor fuerte cabeza alivio migraña tabletas paracetamol cafeina
```

---

### MERCADO LIBRE MX — Listing Optimizado

#### Título
```
Bio Electro 24 Tabletas - Migraña Y Dolor De Cabeza - Alivio Desde 10 Min - Triple Acción
```

#### Descripción
Optimizada para SEO de Mercado Libre con keywords de alta relevancia, estructura de beneficios y especificaciones técnicas.

---

### Imágenes requeridas (ambas plataformas)
| # | Tipo | Contenido |
|---|------|-----------|
| 1 | Producto fondo blanco | Tarro 24 tabs, 85% del frame |
| 2 | Infografía beneficios | "Alivio en 10 min" + "Triple Acción" + "Especialista" |
| 3 | Ingredientes | 3 activos con íconos y función de cada uno |
| 4 | Modo de uso | 1 tab dolor de cabeza / 2 tabs migraña |
| 5 | Lifestyle | Persona aliviada, vuelta a su rutina |
| 6 | Empaque | Todas las caras del producto |
| 7 | A+ Hero (Amazon) | Banner con claim principal y producto |
"""

OUTPUTS["5_plan_medios"] = """## 📊 Plan de Medios — Bio Electro Q2 2026

### Presupuesto total: $1,800,000 MXN (8 semanas)

#### Distribución por plataforma
| Plataforma | % | Inversión | Objetivo principal |
|-----------|---|-----------|-------------------|
| **Meta (FB + IG)** | 40% | $720,000 | Awareness + Conversión |
| **Google (Search + Display)** | 25% | $450,000 | Captura de intención |
| **TikTok** | 15% | $270,000 | Awareness + Educación |
| **YouTube** | 10% | $180,000 | Video views + Consideración |
| **Programmatic** | 5% | $90,000 | Retargeting |
| **Influencers** | 5% | $90,000 | Credibilidad + UGC |

#### Distribución semanal
| Semana | Fase | Inversión | Foco |
|--------|------|-----------|------|
| S1-S2 | Lanzamiento | $500,000 (28%) | Awareness masivo, video reach |
| S3-S4 | Consideración | $400,000 (22%) | Educación, comparativas |
| S5-S6 | Conversión | $500,000 (28%) | Performance, retargeting |
| S7-S8 | Sostenimiento | $400,000 (22%) | Always-on, optimización |

#### KPIs objetivo
| Métrica | Target |
|---------|--------|
| Reach | 8M+ personas |
| Video Views | 3M+ |
| CTR (Search) | >4.5% |
| CPA (e-commerce) | <$35 MXN |
| ROAS | >4x |

#### Reglas de optimización
- Si CTR < 1.5% en semana 2 → pausar creative y rotar
- Si CPA > $50 en semana 3 → redistribuir a canales con mejor performance
- Si un creative tiene >3x promedio de engagement → escalar +30% presupuesto
"""

OUTPUTS["6_campana"] = """## ✍️ Creación de Campaña — Bio Electro

### COPIES SOCIAL (muestra: 6 de 18)

#### Awareness — Meta (Feed)
**Concepto: "El minuto más largo"**
| # | Hook | Copy | CTA |
|---|------|------|-----|
| 1 | "¿Sabes cuánto dura un minuto con migraña?" | Con Bio Electro, el alivio empieza a los 15. Triple acción: 3 activos que trabajan juntos para que tú vuelvas a lo tuyo. | Conoce más |
| 2 | "No es cualquier dolor. No necesitas cualquier pastilla." | Bio Electro es el especialista en migraña y dolor de cabeza. Alivio desde los 15 minutos con fórmula triple acción. | Compra ahora |

#### Consideración — TikTok
**Concepto: "POV: tu migraña vs Bio Electro"**
| # | Hook (3 seg) | Desarrollo | CTA |
|---|-------------|-----------|-----|
| 3 | "POV: llevas 3 horas con migraña y nada funciona" | Corte a: toma Bio Electro → 15 min después → vuelve a la vida normal. Texto overlay: "Triple acción, así de rápido" | Link en bio |
| 4 | "Cosas que NO funcionan para la migraña:" | Lista rápida: "dormir un rato, tomar agua, cerrar los ojos..." → "Lo que SÍ funciona: el especialista" → producto | Bio Electro, así de rápido |

#### Conversión — Google SEM
**Ad Group: Intención de compra**
| Headlines (30 chars) | Descriptions (90 chars) |
|---------------------|------------------------|
| Bio Electro Migraña | Alivio desde 15 min. Fórmula triple acción. El especialista en tu dolor |
| Alivio en 15 Minutos | 3 activos en 1 tableta. Paracetamol + Aspirina + Cafeína. Compra ahora |
| Especialista Migraña | No es un analgésico genérico. Bio Electro fue diseñado para tu migraña |

---

### BRIEF DE IMÁGENES (3 piezas)

#### Imagen 1 — Feed Meta (1080x1080)
- **Concepto:** Split screen: lado izquierdo oscuro/borroso (dolor), lado derecho claro/nítido (alivio)
- **Producto:** Centro, como punto de transición
- **Texto overlay:** "Así de rápido" + "15 min"
- **Paleta:** Azul eléctrico + negro → blanco + dorado

#### Imagen 2 — Story/Reel (1080x1920)
- **Concepto:** Los 3 ingredientes como "equipo de héroes"
- **Visual:** 3 íconos/cápsulas con: Paracetamol (alivia) + AAS (desinflama) + Cafeína (potencia)
- **Texto:** "Triple acción en 1 tableta"

#### Imagen 3 — Display (1200x628)
- **Concepto:** Reloj marcando 15 minutos con producto
- **Texto:** "¿15 minutos? Así de rápido alivia Bio Electro"
- **CTA:** "Compra en Amazon"

---

### GUIONES DE VIDEO (2 piezas)

#### Video 1 — 15 seg (Meta/TikTok)
```
[0-3s] HOOK: Persona sosteniendo cabeza en oficina (dolor visible)
[3-6s] Texto: "¿Otra vez migraña?"
[6-9s] Toma Bio Electro. Close-up producto.
[9-12s] TIME LAPSE: 15 min después → persona sonriendo, trabajando normal
[12-15s] PACK SHOT + "Bio Electro. Así de rápido." + logo
```

#### Video 2 — 30 seg (YouTube pre-roll)
```
[0-3s] HOOK: "¿Sabías que no todos los analgésicos son iguales?"
[3-10s] Animación: analgésico genérico vs Bio Electro (triple acción)
[10-18s] Explicación: "3 activos que trabajan juntos: uno alivia, otro desinflama, otro potencia"
[18-25s] Testimonial rápido: "A los 15 minutos ya estaba bien"
[25-30s] PACK SHOT + "El especialista en migraña. Así de rápido." + CTA
```
"""

OUTPUTS["7_implementacion"] = """## 🚀 Implementación — Bio Electro

### Estado: Listo para ejecutar

#### Meta Ads Manager
| Parámetro | Configuración |
|-----------|--------------|
| **Cuenta** | Genomma Lab MX — Bio Electro |
| **Campaña 1** | Awareness — Reach optimizado |
| **Campaña 2** | Consideration — Video Views |
| **Campaña 3** | Conversion — Purchase (Pixel + CAPI) |
| **Audiencias** | Lookalike 1% compradores · Intereses: migraña, salud, farmacia · Retargeting 30 días |
| **Placements** | Feed + Stories + Reels (auto-optimizado) |
| **Creativos** | 6 copies x 3 imágenes x 2 videos = 36 combinaciones |
| **Budget** | $720,000 / 8 semanas = $12,857/día |

#### Google Ads
| Parámetro | Configuración |
|-----------|--------------|
| **Search** | 3 ad groups: Intención, Brand, Síntomas |
| **Display** | Retargeting + In-market audiences |
| **YouTube** | Pre-roll 15s + 30s, skip después de 5s |
| **Keywords** | 45 keywords (exacta + frase + amplia modificada) |

#### TikTok Ads
| Parámetro | Configuración |
|-----------|--------------|
| **Formato** | In-Feed + TopView (S1) |
| **Audiencia** | 18-45, intereses salud y bienestar |
| **Creativos** | 4 variantes UGC-style |

---
*⚠️ Este agente sube las campañas directamente vía API. Requiere aprobación de Alan antes de activar.*
"""

OUTPUTS["8_data"] = """## 📈 Captura de Data — Bio Electro

### Dashboard diario (ejemplo: Semana 3, Día 15)

#### Resumen cross-platform
| Plataforma | Spend | Impresiones | Clicks | CTR | Conversiones | CPA | ROAS |
|-----------|-------|-------------|--------|-----|-------------|-----|------|
| **Meta** | $12,500 | 450,000 | 8,100 | 1.8% | 142 | $88 | 3.2x |
| **Google Search** | $7,200 | 85,000 | 4,250 | 5.0% | 98 | $73 | 4.8x |
| **Google Display** | $2,800 | 320,000 | 1,280 | 0.4% | 15 | $187 | 1.1x |
| **TikTok** | $4,500 | 380,000 | 5,700 | 1.5% | 45 | $100 | 2.1x |
| **YouTube** | $3,000 | 120,000 | 960 | 0.8% | 12 | $250 | 0.8x |
| **TOTAL** | **$30,000** | **1,355,000** | **20,290** | **1.5%** | **312** | **$96** | **3.1x** |

#### Top 3 creativos por CTR
1. 🥇 "POV: tu migraña vs Bio Electro" (TikTok) — CTR 3.2%
2. 🥈 "No es cualquier dolor" (Meta Feed) — CTR 2.4%
3. 🥉 "¿15 minutos?" (Google Display) — CTR 1.1%

#### Alertas automáticas
- ⚠️ **Google Display** CPA ($187) supera umbral ($120) → considerar pausa
- ⚠️ **YouTube** ROAS (0.8x) por debajo de breakeven → revisar targeting
- ✅ **Google Search** performando sobre target (ROAS 4.8x vs 4.0x objetivo)

#### Acumulado campaña (15 días)
- **Spend total:** $412,500 de $1,800,000 (23%)
- **Reach:** 3.2M personas (40% del objetivo)
- **Conversiones totales:** 4,680
- **CPA promedio:** $88
"""

OUTPUTS["9_optimizacion"] = """## ⚙️ Optimización — Bio Electro (Semana 3)

### Análisis automático de performance

#### Diagnóstico
| Canal | Status | Acción recomendada |
|-------|--------|-------------------|
| Meta | ✅ On track | Escalar creative ganador +20% |
| Google Search | 🟢 Sobre-performando | Aumentar budget de $7,200 a $9,000/día |
| Google Display | 🔴 Bajo-performando | Pausar, reasignar a Search |
| TikTok | 🟡 Mejorando | Mantener, rotar 2 creativos nuevos |
| YouTube | 🔴 Bajo breakeven | Reducir 50%, solo retargeting |

#### Cambios propuestos
```
REDISTRIBUCIÓN DE PRESUPUESTO (pendiente aprobación):
                    Actual    →    Propuesto    Δ
Meta:              $12,500/día → $14,000/día   +$1,500
Google Search:      $7,200/día →  $9,000/día   +$1,800
Google Display:     $2,800/día →     $800/día   -$2,000
TikTok:             $4,500/día →  $4,500/día    $0
YouTube:            $3,000/día →  $1,700/día   -$1,300

Ahorro neto redistribuido: $0 (mismo presupuesto total)
ROAS proyectado: 3.1x → 3.8x
```

#### Creativos: rotación sugerida
- **PAUSAR:** "Reloj 15 minutos" (Display) — fatiga creativa, CTR cayó 40% en 5 días
- **ESCALAR:** "POV migraña" (TikTok) — CTR estable 3.2%, sin fatiga
- **NUEVO:** Producir variante UGC del creative ganador de Meta

---
*⏳ Esperando aprobación de Alan para ejecutar cambios*

**[Aprobar cambios]** · **[Modificar]** · **[Rechazar]**
"""

OUTPUTS["10_radar"] = """## 📡 Radar de Tendencias — Reporte Semanal

### Semana del 16-22 Marzo 2026

#### 🔥 Tendencias de contenido
1. **"Get Ready With Me" medicinal** — Trend en TikTok: personas mostrando su rutina cuando les da migraña. 12M views en la última semana. **Oportunidad para Bio Electro: sponsorear o crear versión propia.**

2. **Contenido "Science Behind"** — Videos explicando la ciencia detrás de productos cotidianos están teniendo 3x más engagement que contenido lifestyle. **Oportunidad: video de cómo funciona la sinergia de los 3 activos.**

3. **Formato "Duet/Stitch" con doctores** — Neurólogos en TikTok reaccionando a mitos sobre migraña. **Oportunidad: colaboración con neurólogo influencer.**

#### 📱 Actualizaciones de plataformas
- **Meta:** Nuevos formatos de Reels Ads con CTA integrado (beta). Considerar para siguiente rotación creativa.
- **TikTok:** Search Ads disponibles en México desde marzo. Keywords de salud ahora permitidas con restricciones.
- **Google:** Performance Max ahora permite exclusión de placements. Activar para Bio Electro.

#### 💊 Movimientos de competencia
- **Cafiaspirina** lanzó campaña nueva en Meta con 8 creativos. Enfoque: "doble acción". Budget estimado: alto.
- **Advil** probando influencer marketing con 3 micro-influencers fitness.
- **Ningún competidor** usando TikTok Search Ads aún — first mover advantage disponible.

#### 🛒 E-commerce
- **Amazon MX:** Categoría "dolor de cabeza" creció 15% en búsquedas vs mes anterior.
- **Mercado Libre:** Nuevo formato de video en listings disponible. Activar para Bio Electro.

#### Acción sugerida
1. Producir video "Science Behind Bio Electro" para TikTok esta semana
2. Activar TikTok Search Ads (first mover en categoría)
3. Monitorear campaña nueva de Cafiaspirina y reportar en 48hrs
"""

# ─── Sidebar ───
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <h2 style="margin: 0; color: #1e40af;">⚡ Genomma AI</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Plataforma de Agentes Inteligentes</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Selector de marca
    st.markdown("#### Marca")
    marca = st.selectbox(
        "Selecciona marca",
        ["Bio Electro", "Tío Nacho", "Suerox", "Nikzon", "Cicatricure"],
        label_visibility="collapsed"
    )

    st.divider()

    # Pipeline visual
    st.markdown("#### Pipeline de Agentes")

    # Seleccionar agente
    if "selected_agent" not in st.session_state:
        st.session_state.selected_agent = None
    if "running" not in st.session_state:
        st.session_state.running = False
    if "output_shown" not in st.session_state:
        st.session_state.output_shown = False

    for key, agent in AGENTS.items():
        status_class = f"status-{agent['status']}"
        status_text = {"ready": "Listo", "progress": "En desarrollo", "pending": "Próximamente"}[agent["status"]]

        is_selected = st.session_state.selected_agent == key

        if st.button(
            f"{agent['icon']}  {agent['num']}. {agent['name']}",
            key=f"btn_{key}",
            use_container_width=True,
            disabled=(agent["status"] == "pending" and marca != "Bio Electro")
        ):
            st.session_state.selected_agent = key
            st.session_state.output_shown = False
            st.session_state.running = False
            st.rerun()

    st.divider()
    st.markdown(f"""
    <div style="text-align: center; color: #94a3b8; font-size: 0.75rem;">
        Pre-check regulatorio: capa transversal<br>
        Aplica a: Sitio Web · E-retailers · Campaña
    </div>
    """, unsafe_allow_html=True)

# ─── Main Content ───

# Header
st.markdown(f"""
<div class="main-header">
    <h1>⚡ Plataforma de Agentes IA — Genomma Lab</h1>
    <p>Automatización inteligente del ciclo completo de campañas digitales</p>
</div>
""", unsafe_allow_html=True)

# Métricas
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="metric-card">
        <h3>11</h3>
        <p>Agentes en pipeline</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="metric-card">
        <h3>7</h3>
        <p>Listos para usar</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="metric-card">
        <h3>~45 min</h3>
        <p>Pipeline completo</p>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="metric-card">
        <h3>80%</h3>
        <p>Reducción de tiempo</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Área principal
if st.session_state.selected_agent is None:
    # Vista inicial — pipeline completo
    st.markdown("### Flujo completo de agentes")
    st.markdown("""
    <div class="pipeline-container">
        <div style="text-align: center; line-height: 2.5;">
            <span class="pipeline-step step-complete">🔍 0. Research</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-complete">🎯 1. Estrategia</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-complete">📖 2. Brand Book</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-current">🌐 3. Sitio Web</span>
            <span style="color: #94a3b8;"> · </span>
            <span class="pipeline-step step-complete">🛒 4. E-retailers</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-complete">📊 5. Plan de Medios</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-complete">✍️ 6. Campaña</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-pending">🚀 7. Implementación</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-pending">📈 8. Data</span>
            <span style="color: #94a3b8;"> → </span>
            <span class="pipeline-step step-pending">⚙️ 9. Optimización</span>
            <br><br>
            <span class="pipeline-step step-pending">📡 10. Radar de Tendencias (background continuo)</span>
            <span style="color: #94a3b8;"> · </span>
            <span class="pipeline-step step-current">🛡️ Pre-check Regulatorio (transversal)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")
    st.info(f"👈 Selecciona un agente del panel izquierdo para ver su output con **{marca}**")

else:
    # Vista de agente seleccionado
    agent = AGENTS[st.session_state.selected_agent]

    col_info, col_action = st.columns([3, 1])
    with col_info:
        st.markdown(f"### {agent['icon']} Agente {agent['num']}: {agent['name']}")
        st.markdown(f"*{agent['sub']}*")
    with col_action:
        status_text = {"ready": "✅ Listo", "progress": "🔧 En desarrollo", "pending": "⏳ Próximamente"}[agent["status"]]
        st.markdown(f"**Status:** {status_text}")
        st.markdown(f"**Tiempo estimado:** {agent['time']}")

    st.divider()

    # Input section
    with st.expander("📥 Input del agente", expanded=not st.session_state.output_shown):
        if st.session_state.selected_agent == "0_research":
            st.text_input("Marca", marca, disabled=True)
            st.text_input("Categoría", "Analgésicos OTC — Dolor de cabeza y migraña")
            st.text_input("Mercado", "México")
            st.multiselect("Módulos de research", ["0A Estratégico", "0B Operativo Digital", "0C E-commerce", "0D Interno"], ["0A Estratégico", "0B Operativo Digital", "0C E-commerce", "0D Interno"])
        elif st.session_state.selected_agent == "1_estrategia":
            st.text_input("Marca", marca, disabled=True)
            st.text_area("Contexto de negocio", "Share #2 en dolor de cabeza OTC, #1 en migraña. Crecimiento 8% YoY. Percepción de marca positiva pero legado de 'producto para la cruda'.")
            st.text_input("Objetivo", "Definir norte estratégico para 2026-2027")
        elif st.session_state.selected_agent == "2_brandbook":
            st.text_input("Marca", marca, disabled=True)
            st.radio("Modo", ["B — Generar desde cero", "A — Estructurar existente"])
            st.text_input("Estrategia aprobada", "Opción A: Dueño de la Migraña")
        elif st.session_state.selected_agent == "6_campana":
            st.text_input("Marca", marca, disabled=True)
            st.multiselect("Outputs", ["Copies Social", "Copies SEM", "Briefs de Imagen", "Guiones de Video"], ["Copies Social", "Copies SEM", "Briefs de Imagen", "Guiones de Video"])
            st.text_input("Concepto creativo", "Alivio que no espera — El especialista en migraña")
            st.multiselect("Plataformas", ["Meta", "TikTok", "Google", "YouTube"], ["Meta", "TikTok", "Google", "YouTube"])
        else:
            st.text_input("Marca", marca, disabled=True)
            st.text_input("Input", f"Output de agentes anteriores ({agent['name']})")

    # Botón ejecutar
    if not st.session_state.output_shown:
        if st.button(f"▶️  Ejecutar Agente {agent['num']}: {agent['name']}", use_container_width=True):
            st.session_state.running = True
            st.session_state.output_shown = True
            st.rerun()

    # Output
    if st.session_state.output_shown and st.session_state.selected_agent in OUTPUTS:
        # Simular "generación"
        with st.status(f"Ejecutando Agente {agent['num']}: {agent['name']}...", expanded=True) as status:
            st.write("Conectando con modelo de IA...")
            time.sleep(0.8)
            st.write(f"Procesando información de {marca}...")
            time.sleep(0.8)
            st.write("Generando output...")
            time.sleep(0.6)
            if st.session_state.selected_agent in ["6_campana", "2_brandbook"]:
                st.write("Aplicando pre-check regulatorio...")
                time.sleep(0.5)
            st.write("✅ Completado")
            status.update(label=f"Agente {agent['num']} completado en {agent['time']}", state="complete")

        st.markdown("### 📤 Output generado")
        st.markdown(f"""<div class="output-container">""", unsafe_allow_html=True)
        st.markdown(OUTPUTS[st.session_state.selected_agent])
        st.markdown("</div>", unsafe_allow_html=True)

        # Acciones post-output
        st.markdown("")
        col_a, col_b, col_c, col_d = st.columns(4)
        with col_a:
            st.button("📋 Copiar output")
        with col_b:
            st.button("📄 Exportar PDF")
        with col_c:
            st.button("✏️ Editar y re-generar")
        with col_d:
            next_agents = list(AGENTS.keys())
            current_idx = next_agents.index(st.session_state.selected_agent)
            if current_idx < len(next_agents) - 1:
                next_key = next_agents[current_idx + 1]
                next_agent = AGENTS[next_key]
                st.button(f"➡️ Siguiente: {next_agent['name']}")

    elif st.session_state.output_shown:
        st.info("Este agente está en desarrollo. El output estará disponible próximamente.")
