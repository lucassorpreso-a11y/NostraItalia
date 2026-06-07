import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# ── Configuração da página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Nostra Itália — Análise Competitiva",
    page_icon="🍕",
    layout="wide",
)

# ── CSS — Tema Itália com alto contraste ─────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Lato:wght@300;400;700&display=swap');

html, body, [class*="css"] { font-family: 'Lato', sans-serif; }

/* Fundo geral escuro para contraste */
.stApp { background-color: #0f1f0f; }
section[data-testid="stMain"] > div { background-color: #0f1f0f; }

/* Sidebar */
[data-testid="stSidebar"] { background: #0a150a !important; border-right: 2px solid #2d6a4f; }
[data-testid="stSidebar"] * { color: #d4edda !important; }
[data-testid="stSidebar"] hr { border-color: #2d6a4f !important; }
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: #1a3a1a !important; color: #d4edda !important; border-color: #4a7c59 !important;
}

/* Hero */
.hero {
    background: linear-gradient(135deg, #1a472a 0%, #2d6a4f 50%, #1a472a 100%);
    border-radius: 14px; padding: 28px 36px 22px;
    margin-bottom: 24px; position: relative; overflow: hidden;
    border: 1px solid #4a7c59;
}
.hero::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 6px;
    background: linear-gradient(90deg, #ce2b37 33%, #ffffff 33% 66%, #009246 66%);
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 30px; font-weight: 700; color: #ffffff; margin: 0;
    text-shadow: 0 1px 3px rgba(0,0,0,0.4);
}
.hero-sub { font-size: 13px; color: #a8d5b5; margin-top: 5px; letter-spacing: 2px; text-transform: uppercase; }
.hero-flag { position: absolute; right: 36px; top: 50%; transform: translateY(-50%); font-size: 56px; opacity: 0.4; }

/* Métricas */
[data-testid="metric-container"] {
    background: #1a2e1a !important;
    border: 1px solid #2d6a4f !important;
    border-top: 4px solid #c8860a !important;
    border-radius: 10px !important;
    padding: 14px 18px !important;
}
[data-testid="metric-container"] label {
    color: #a8d5b5 !important; font-size: 11px !important;
    text-transform: uppercase; letter-spacing: 0.8px;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 26px !important;
}
[data-testid="metric-container"] [data-testid="stMetricDelta"] { color: #a8d5b5 !important; }

/* Títulos de seção */
.sec-title {
    font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 700;
    color: #ffffff; margin: 22px 0 12px;
    padding-bottom: 7px; border-bottom: 2px solid #2d6a4f;
    display: flex; align-items: center; gap: 8px;
}
.sec-num {
    background: #c8860a; color: #fff; font-size: 12px; font-weight: 700;
    width: 24px; height: 24px; border-radius: 50%;
    display: inline-flex; align-items: center; justify-content: center;
    flex-shrink: 0; font-family: 'Lato', sans-serif;
}

/* Cards */
.card {
    background: #1a2e1a; border: 1px solid #2d6a4f;
    border-radius: 12px; padding: 18px 20px; margin-bottom: 14px;
}
.card-title {
    font-size: 11px; font-weight: 700; color: #a8d5b5;
    text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px;
}

/* Info rows */
.info-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 8px 0; border-bottom: 1px solid #2a4a2a; font-size: 13px; color: #d4edda;
}
.info-row:last-child { border-bottom: none; }
.info-key { color: #a8d5b5; font-size: 11px; text-transform: uppercase; letter-spacing: 0.6px; }

/* Badges */
.badge { display: inline-block; padding: 3px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.3px; }
.badge-green { background: #155724; color: #d4edda; border: 1px solid #28a745; }
.badge-red   { background: #721c24; color: #f8d7da; border: 1px solid #dc3545; }
.badge-amber { background: #856404; color: #fff3cd; border: 1px solid #ffc107; }
.badge-gray  { background: #2d3748; color: #e2e8f0; border: 1px solid #4a5568; }

/* Stripe italiana */
.italy-stripe {
    height: 4px; border-radius: 2px; margin: 18px 0;
    background: linear-gradient(90deg, #ce2b37 33%, #ffffff 33% 66%, #009246 66%);
}

/* Cabeçalho da pizzaria individual */
.piz-header {
    background: linear-gradient(135deg, #0a2e1a 0%, #1a472a 50%, #0a2e1a 100%);
    border-radius: 12px; padding: 20px 24px; margin-bottom: 20px;
    border: 1px solid #4a7c59; border-left: 6px solid #c8860a;
    position: relative; overflow: hidden;
}
.piz-header::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
    background: linear-gradient(90deg, #ce2b37 33%, #ffffff 33% 66%, #009246 66%);
}
.piz-name { font-family: 'Playfair Display', serif; font-size: 24px; color: #ffffff; margin: 0; font-weight: 700; }
.piz-sub  { color: #a8d5b5; font-size: 12px; margin-top: 4px; letter-spacing: 0.5px; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #0a1f0a; border-radius: 10px; padding: 4px;
    border: 1px solid #2d6a4f; gap: 2px;
}
.stTabs [data-baseweb="tab"] {
    color: #a8d5b5 !important; font-weight: 700; font-size: 12px;
    text-transform: uppercase; letter-spacing: 0.5px;
    padding: 8px 14px; border-radius: 6px;
}
.stTabs [aria-selected="true"] {
    background: #1a472a !important; color: #ffffff !important;
    border-bottom: 3px solid #c8860a !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #1a2e1a; border: 2px dashed #4a7c59; border-radius: 10px; padding: 12px;
}
[data-testid="stFileUploader"] * { color: #d4edda !important; }

/* Expander (seções) */
.stExpander {
    background: #1a2e1a !important; border: 1px solid #2d6a4f !important;
    border-radius: 10px !important; margin-bottom: 10px;
}
.stExpander summary { color: #ffffff !important; }

/* Divisor de seção */
.section-divider {
    background: #1a2e1a; border: 1px solid #2d6a4f; border-left: 5px solid #c8860a;
    border-radius: 10px; padding: 12px 18px; margin: 20px 0 14px;
    display: flex; align-items: center; gap: 12px;
}
.section-divider-icon { font-size: 20px; }
.section-divider-title {
    font-family: 'Playfair Display', serif; font-size: 16px;
    font-weight: 700; color: #ffffff; margin: 0;
}
.section-divider-sub { font-size: 11px; color: #a8d5b5; margin: 2px 0 0; }

/* Barra de score */
.score-bar-wrap { background: #0a1f0a; border-radius: 6px; height: 10px; margin-top: 6px; }
.score-bar-fill { height: 100%; border-radius: 6px; }

/* Texto geral */
p, span, div, label { color: #d4edda; }
h1, h2, h3 { color: #ffffff; }
</style>
""", unsafe_allow_html=True)

# ── Paleta e helpers corrigidos ──────────────────────────────────────────────
def hex_to_rgba(h, a):
    h = h.strip("#")
    if len(h) == 6:
        return f"rgba({int(h[0:2],16)}, {int(h[2:4],16)}, {int(h[4:6],16)}, {a})"
    return "rgba(0,0,0,0.1)"

GREEN  = "#28a745"; GOLD = "#ffc107"; RED = "#dc3545"
DARK_GREEN = "#1a472a"; OLIVE = "#4a7c59"
CHART_BG   = "#0f1f0f"
GRID_COLOR = "#2d4a2d"
TEXT_COLOR = "#d4edda"

PALETTE = ["#28a745","#ffc107","#dc3545","#17a2b8","#fd7e14","#6f42c1","#20c997","#e83e8c"]

# TEMA GLOBAL DO PLOTLY (Evita o erro do update_layout)
pio.templates["nostra"] = go.layout.Template(
    layout=dict(
        paper_bgcolor=CHART_BG,
        plot_bgcolor="#132213",
        font=dict(family="Lato", color=TEXT_COLOR),
        xaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, color=TEXT_COLOR),
        yaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, color=TEXT_COLOR),
        polar=dict(
            bgcolor="#132213",
            radialaxis=dict(gridcolor=GRID_COLOR, color=TEXT_COLOR),
            angularaxis=dict(gridcolor=GRID_COLOR, color=TEXT_COLOR)
        ),
        legend=dict(font=dict(color=TEXT_COLOR), bgcolor="rgba(0,0,0,0)")
    )
)
pio.templates.default = "nostra"

QUAL_MAP = {
    "Excelente": 5, "Bom": 4, "Mediano": 3, "Ruim": 2, "Péssimo": 1,
    "Preço justo pela qualidade oferecida": 5,
    "Vale o preço cobrado": 4,
    "Podia ter melhor custo benefício": 3,
    "Não vale o preço": 1,
    "Instântaneo": 5, "Até 5 minutos": 4, "Mais de 10 minutos": 2,
}

QUAL_COLOR_MAP = {
    "Excelente": GREEN, "Bom": "#20c997",
    "Mediano": GOLD, "Ruim": "#fd7e14", "Péssimo": RED,
    "Instântaneo": GREEN, "Até 5 minutos": GOLD, "Mais de 10 minutos": RED,
}

def q2n(v): return QUAL_MAP.get(str(v).strip(), 3)

def badge(v):
    v = str(v).strip()
    good = {"Excelente","Bom","Sim","Instântaneo","Até 5 minutos",
            "Preço justo pela qualidade oferecida","Vale o preço cobrado","IA"}
    bad  = {"Ruim","Péssimo","Não","Não vale o preço","Mais de 10 minutos"}
    if v in good:   cls = "badge-green"
    elif v in bad:  cls = "badge-red"
    else:           cls = "badge-amber"
    return f'<span class="badge {cls}">{v}</span>'

def score_color(s):
    if s >= 4.0: return GREEN
    if s >= 3.0: return GOLD
    return RED

def stars(n):
    n = max(0, min(5, round(float(n))))
    return "★" * n + "☆" * (5 - n)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 📂 Dados")
    uploaded = st.file_uploader("Selecione o arquivo .xlsx", type=["xlsx"])
    st.markdown("---")
    st.markdown("**Sheets esperadas:**")
    for s in ["Pizza", "Ligação", "Aplicativo", "Whastapp"]:
        st.markdown(f"• {s}")
    st.markdown("---")
    st.markdown(
        "<small style='color:#6aaa7e'>Nostra Itália © 2024<br>Análise Competitiva</small>",
        unsafe_allow_html=True,
    )

# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-flag">🇮🇹</div>
  <div class="hero-title">Análise Competitiva de Pizzarias</div>
  <div class="hero-sub">Benchmark de concorrentes · Nostra Itália</div>
</div>
""", unsafe_allow_html=True)

if uploaded is None:
    st.markdown("""
    <div style="background:#1a2e1a;border:2px dashed #4a7c59;border-radius:12px;
                padding:40px;text-align:center;margin-top:20px">
      <div style="font-size:48px;margin-bottom:12px">📂</div>
      <div style="font-size:18px;color:#ffffff;font-weight:700;margin-bottom:6px">
        Faça o upload do arquivo Excel
      </div>
      <div style="color:#a8d5b5;font-size:14px">
        Carregue o arquivo <b>Base_de_Dados_Nostra_Itália.xlsx</b> na barra lateral para começar
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Leitura e limpeza ─────────────────────────────────────────────────────────
@st.cache_data
def load_data(file):
    return pd.read_excel(file, sheet_name=None)

xl = load_data(uploaded)

def get_sheet(*names):
    for name in names:
        for k in xl:
            if k.strip().lower() == name.strip().lower():
                df = xl[k].copy()
                df.columns = df.columns.str.strip()
                return df
    return None

df_pizza = get_sheet("Pizza")
df_lig   = get_sheet("Ligação", "Ligacao")
df_app   = get_sheet("Aplicativo")
df_wpp   = get_sheet("Whastapp", "WhatsApp")

if df_pizza is None:
    st.error("❌ Sheet 'Pizza' não encontrada. Verifique o arquivo.")
    st.stop()

# ── Mapeamento de colunas (Agora com a trava de segurança completa) ─────────
PIZZA_COL   = df_pizza.columns[0]
PIZZA_QUALS = [c for c in df_pizza.columns if c.startswith("Qualidade da Pizza")]
FORNO_COL   = next((c for c in df_pizza.columns if "forno" in c.lower()), None)
TEMPO_COL   = next((c for c in df_pizza.columns if "Tempo" in c), None)
PRECO_COL   = next((c for c in df_pizza.columns if "Valor" in c), None)

LIG_CL    = next((c for c in df_lig.columns   if "Clareza"   in c), None) if df_lig is not None else None
LIG_SI    = next((c for c in df_lig.columns   if "Simpatia"  in c), None) if df_lig is not None else None
LIG_RA    = next((c for c in df_lig.columns   if "Rapidez"   in c), None) if df_lig is not None else None
LIG_CUSTO = next((c for c in df_lig.columns   if "Custo"     in c or "Rela" in c), None) if df_lig is not None else None
LIG_CAD   = next((c for c in df_lig.columns   if "cadastro"  in c.lower()), None) if df_lig is not None else None
LIG_ATEN  = next((c for c in df_lig.columns   if "Atendente" in c), None) if df_lig is not None else None

APP_FOTO  = next((c for c in df_app.columns   if "foto"      in c.lower()), None) if df_app is not None else None
APP_NOTA  = next((c for c in df_app.columns   if "Avalia"    in c), None) if df_app is not None else None
APP_ORG   = next((c for c in df_app.columns   if "Organiz"   in c), None) if df_app is not None else None
APP_PAG   = next((c for c in df_app.columns   if "pagamento" in c.lower()), None) if df_app is not None else None
APP_AVAL  = next((c for c in df_app.columns   if "Quantidade"in c), None) if df_app is not None else None

WPP_TIPO  = next((c for c in df_wpp.columns   if "tipo"      in c.lower() or "comunicação" in c.lower()), None) if df_wpp is not None else None
WPP_TEMPO = next((c for c in df_wpp.columns   if "Tempo"     in c), None) if df_wpp is not None else None
WPP_CL    = next((c for c in df_wpp.columns   if "Clareza"   in c), None) if df_wpp is not None else None
WPP_SI    = next((c for c in df_wpp.columns   if "Simpatia"  in c), None) if df_wpp is not None else None
WPP_RA    = next((c for c in df_wpp.columns   if "Rapidez"   in c), None) if df_wpp is not None else None

pizzarias = df_pizza[PIZZA_COL].str.strip().tolist()
N = len(pizzarias)

CRITERIOS_PIZZA = [c.split("[")[-1].replace("]","").strip() for c in PIZZA_QUALS]

# ── Scores ────────────────────────────────────────────────────────────────────
def pizza_score(i):
    vals = []
    for c in PIZZA_QUALS:
        val = df_pizza.iloc[i][c]
        if pd.notna(val):
            try: vals.append(float(val))
            except: pass
    return round(sum(vals) / len(vals), 2) if vals else 0.0

def lig_score(i):
    if df_lig is None or i >= len(df_lig): return 3.0
    cols = [c for c in [LIG_CL, LIG_SI, LIG_RA] if c]
    vals = [q2n(str(df_lig.iloc[i][c]).strip()) for c in cols]
    return round(sum(vals) / len(vals), 2) if vals else 3.0

def app_score(i):
    if df_app is None or i >= len(df_app): return 3.0
    try: nota = float(df_app.iloc[i][APP_NOTA]) if APP_NOTA else 3.0
    except: nota = 3.0
    try: org  = float(df_app.iloc[i][APP_ORG])  if APP_ORG  else 3.0
    except: org = 3.0
    return round((nota + org) / 2, 2)

def wpp_score(i):
    if df_wpp is None or i >= len(df_wpp): return 3.0
    row   = df_wpp.iloc[i]
    tempo = q2n(str(row[WPP_TEMPO]).strip()) if WPP_TEMPO else 3.0
    cols  = [c for c in [WPP_CL, WPP_SI, WPP_RA] if c]
    vals  = [q2n(str(row[c]).strip()) for c in cols]
    qual  = sum(vals) / len(vals) if vals else 3.0
    return round(qual * 0.7 + tempo * 0.3, 2)

def total_score(i):
    return round(
        pizza_score(i) * 0.35 + lig_score(i) * 0.25 +
        app_score(i)   * 0.20 + wpp_score(i) * 0.20, 2
    )

PS  = [pizza_score(i) for i in range(N)]
LS  = [lig_score(i)   for i in range(N)]
AS  = [app_score(i)   for i in range(N)]
WS  = [wpp_score(i)   for i in range(N)]
TS  = [total_score(i) for i in range(N)]

# Tratamento para preços
raw_precos = df_pizza[PRECO_COL].tolist() if PRECO_COL else [0.0] * N
precos = []
for p in raw_precos:
    try: precos.append(float(p))
    except: precos.append(0.0)

rank_order = sorted(range(N), key=lambda x: TS[x], reverse=True)
rank_pos   = {i: rank_order.index(i) for i in range(N)}
MEDALS     = {0: "🥇", 1: "🥈", 2: "🥉"}

# ═════════════════════════════════════════════════════════════════════════════
# ABAS INDIVIDUAIS E COMPARATIVO
# ═════════════════════════════════════════════════════════════════════════════
tab_labels = [f"🍕 {p}" for p in pizzarias] + ["📊 Comparativo Geral"]
tabs = st.tabs(tab_labels)

for idx, piz in enumerate(pizzarias):
    with tabs[idx]:
        rank  = rank_pos[idx]
        medal = MEDALS.get(rank, f"#{rank + 1}")
        sc    = TS[idx]

        # Cabeçalho
        st.markdown(f"""
        <div class="piz-header">
          <div class="piz-name">{medal} {piz}</div>
          <div class="piz-sub">
            Score geral: <strong style="color:#ffc107;font-size:17px">{sc:.2f}/5.00</strong>
            &nbsp;·&nbsp; Ranking #{rank + 1} de {N} pizzarias avaliadas
          </div>
        </div>
        """, unsafe_allow_html=True)

        # KPIs
        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("🍕 Pizza",         f"{PS[idx]:.2f}/5")
        k2.metric("📞 Ligação",       f"{LS[idx]:.2f}/5")
        k3.metric("📱 Aplicativo",    f"{AS[idx]:.2f}/5")
        k4.metric("💬 WhatsApp",      f"{WS[idx]:.2f}/5")
        k5.metric("💰 Preço",         f"R$ {precos[idx]:.2f}" if precos[idx] else "—")

        st.markdown('<div class="italy-stripe"></div>', unsafe_allow_html=True)

        # ── SEÇÃO 1: PIZZA ────────────────────────────────────────────────────
        st.markdown("""
        <div class="section-divider">
          <span class="section-divider-icon">🍕</span>
          <div>
            <div class="section-divider-title">Seção 1 — Qualidade da Pizza</div>
            <div class="section-divider-sub">Tipo de forno, critérios sensoriais e tempo de entrega</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        col_s1a, col_s1b = st.columns([2, 3])

        with col_s1a:
            forno = df_pizza.iloc[idx][FORNO_COL] if FORNO_COL else "—"
            tempo = df_pizza.iloc[idx][TEMPO_COL] if TEMPO_COL else "—"
            preco = precos[idx]

            st.markdown(f"""
            <div class="card">
              <div class="card-title">ℹ️ Informações gerais</div>
              <div class="info-row"><span class="info-key">Tipo de forno</span><strong style="color:#ffffff">{forno}</strong></div>
              <div class="info-row"><span class="info-key">Tempo estimado</span><span>{tempo}</span></div>
              <div class="info-row"><span class="info-key">Valor da pizza</span><strong style="color:#ffc107;font-size:15px">R$ {preco:.2f}</strong></div>
              <div class="info-row"><span class="info-key">Score pizza</span><span style="color:{score_color(PS[idx])};font-size:15px">{stars(PS[idx])} &nbsp; {PS[idx]:.2f}</span></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="card"><div class="card-title">📋 Notas por critério</div>', unsafe_allow_html=True)
            for crit, col in zip(CRITERIOS_PIZZA, PIZZA_QUALS):
                try: nota = float(df_pizza.iloc[idx][col])
                except: nota = 0.0
                st.markdown(f"""
                <div class="info-row">
                  <span class="info-key">{crit}</span>
                  <div style="display:flex;align-items:center;gap:8px;flex:1;margin-left:12px">
                    <div class="score-bar-wrap" style="flex:1"><div class="score-bar-fill" style="width:{int(nota/5*100)}%;background:{score_color(nota)}"></div></div>
                    <strong style="color:{score_color(nota)};min-width:20px;text-align:right">{nota:.1f}</strong>
                  </div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with col_s1b:
            media_pizza = []
            for c in PIZZA_QUALS:
                soma, count = 0, 0
                for j in range(N):
                    try:
                        soma += float(df_pizza.iloc[j][c])
                        count += 1
                    except: pass
                media_pizza.append(soma/count if count > 0 else 0)
                
            vals_pizza = []
            for c in PIZZA_QUALS:
                try: vals_pizza.append(float(df_pizza.iloc[idx][c]))
                except: vals_pizza.append(0.0)

            fig_r = go.Figure()
            fig_r.add_trace(go.Scatterpolar(r=vals_pizza + [vals_pizza[0]], theta=CRITERIOS_PIZZA + [CRITERIOS_PIZZA[0]], fill='toself', name=piz, line=dict(color=PALETTE[idx%len(PALETTE)], width=2.5), fillcolor=hex_to_rgba(PALETTE[idx%len(PALETTE)], 0.35)))
            fig_r.add_trace(go.Scatterpolar(r=media_pizza + [media_pizza[0]], theta=CRITERIOS_PIZZA + [CRITERIOS_PIZZA[0]], fill='toself', name="Média geral", line=dict(color="#6c757d", width=1.5, dash="dot"), fillcolor="rgba(108, 117, 125, 0.15)"))
            
            fig_r.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 5])),
                height=360, margin=dict(l=40, r=40, t=40, b=60),
                legend=dict(orientation="h", y=-0.15),
                title=dict(text="Radar de critérios vs. média geral", font=dict(size=13), x=0.5),
            )
            st.plotly_chart(fig_r, use_container_width=True, key=f"radar_piz_{idx}")

        # ── SEÇÃO 2: LIGAÇÃO ──────────────────────────────────────────────────
        st.markdown("""
        <div class="section-divider">
          <span class="section-divider-icon">📞</span>
          <div>
            <div class="section-divider-title">Seção 2 — Atendimento por Ligação</div>
            <div class="section-divider-sub">Clareza, simpatia, rapidez e custo-benefício percebido</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        col_s2a, col_s2b, col_s2c = st.columns(3)

        if df_lig is not None and idx < len(df_lig):
            rl     = df_lig.iloc[idx]
            cad_v  = str(rl[LIG_CAD]).strip()   if LIG_CAD   else "—"
            aten_v = str(rl[LIG_ATEN]).strip()  if LIG_ATEN  else "—"
            cl_v   = str(rl[LIG_CL]).strip()    if LIG_CL    else "—"
            si_v   = str(rl[LIG_SI]).strip()    if LIG_SI    else "—"
            ra_v   = str(rl[LIG_RA]).strip()    if LIG_RA    else "—"
            cu_v   = str(rl[LIG_CUSTO]).strip() if LIG_CUSTO else "—"

            with col_s2a:
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">📋 Dados do atendimento</div>
                  <div class="info-row"><span class="info-key">Atendente</span><span>{aten_v}</span></div>
                  <div class="info-row"><span class="info-key">Cadastro efetuado</span>{badge(cad_v)}</div>
                  <div class="info-row"><span class="info-key">Score ligação</span><span style="color:{score_color(LS[idx])};font-size:15px">{stars(LS[idx])} {LS[idx]:.2f}</span></div>
                </div>
                """, unsafe_allow_html=True)

            with col_s2b:
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">🎯 Qualidade do atendimento</div>
                  <div class="info-row"><span class="info-key">Clareza</span>{badge(cl_v)}</div>
                  <div class="info-row"><span class="info-key">Simpatia</span>{badge(si_v)}</div>
                  <div class="info-row"><span class="info-key">Rapidez</span>{badge(ra_v)}</div>
                </div>
                """, unsafe_allow_html=True)

            with col_s2c:
                custo_color = {"Preço justo pela qualidade oferecida": GREEN, "Vale o preço cobrado": "#20c997", "Podia ter melhor custo benefício": GOLD, "Não vale o preço": RED}.get(cu_v, GOLD)
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">💰 Custo-benefício</div>
                  <div style="text-align:center;padding:20px 0">
                    <div style="font-size:36px;margin-bottom:8px">{"😄" if custo_color == GREEN else "🙂" if custo_color == "#20c997" else "😐" if custo_color == GOLD else "😟"}</div>
                    <div style="color:{custo_color};font-weight:700;font-size:13px;text-align:center">{cu_v}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

            fig_lig = go.Figure(go.Bar(
                x=["Clareza", "Simpatia", "Rapidez"], y=[q2n(cl_v), q2n(si_v), q2n(ra_v)],
                marker_color=[QUAL_COLOR_MAP.get(cl_v, GOLD), QUAL_COLOR_MAP.get(si_v, GOLD), QUAL_COLOR_MAP.get(ra_v, GOLD)],
                text=[cl_v, si_v, ra_v], textposition="outside", textfont=dict(color=TEXT_COLOR, size=11),
            ))
            fig_lig.update_layout(
                height=220, margin=dict(l=10, r=10, t=20, b=10),
                yaxis=dict(range=[0, 6]),
                showlegend=False,
                title=dict(text="Notas de atendimento (ligação)", font=dict(size=13), x=0.5),
            )
            st.plotly_chart(fig_lig, use_container_width=True, key=f"bar_lig_{idx}")

        # ── SEÇÃO 3: APP ──────────────────────────────────────────────────────
        st.markdown("""
        <div class="section-divider">
          <span class="section-divider-icon">📱</span>
          <div>
            <div class="section-divider-title">Seção 3 — Presença no Aplicativo</div>
            <div class="section-divider-sub">Avaliações, organização, fotos e formas de pagamento</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        col_s3a, col_s3b = st.columns([1, 2])

        if df_app is not None and idx < len(df_app):
            ra     = df_app.iloc[idx]
            foto_v = str(ra[APP_FOTO]).strip()  if APP_FOTO  else "—"
            try: nota_v = float(ra[APP_NOTA]) if APP_NOTA else 0.0
            except: nota_v = 0.0
            try: org_v = float(ra[APP_ORG]) if APP_ORG else 0.0
            except: org_v = 0.0
            pag_v  = str(ra[APP_PAG]).strip()   if APP_PAG   else "—"
            aval_v = str(ra[APP_AVAL]).strip()  if APP_AVAL  else "—"

            with col_s3a:
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">📱 Dados do aplicativo</div>
                  <div class="info-row"><span class="info-key">Foto das pizzas</span>{badge(foto_v)}</div>
                  <div class="info-row"><span class="info-key">Nota no app</span><span style="color:{GOLD}">{stars(nota_v)} {nota_v}/5</span></div>
                  <div class="info-row"><span class="info-key">Organização</span><span>{org_v}/5</span></div>
                  <div class="info-row"><span class="info-key">Pagamentos</span>{badge(pag_v)}</div>
                  <div class="info-row"><span class="info-key">Nº avaliações</span><span style="color:#17a2b8">{aval_v}</span></div>
                </div>
                """, unsafe_allow_html=True)

            with col_s3b:
                fig_app_chart = go.Figure(go.Bar(
                    x=["Nota no app", "Organização do app", "Score geral app"],
                    y=[nota_v, org_v, AS[idx]],
                    marker_color=[GREEN, "#17a2b8", GOLD],
                    text=[f"{nota_v}/5", f"{org_v}/5", f"{AS[idx]:.2f}"], textposition="outside", width=0.5,
                ))
                fig_app_chart.update_layout(
                    height=280, margin=dict(l=10, r=10, t=30, b=20),
                    yaxis=dict(range=[0, 6.5]),
                    showlegend=False,
                    title=dict(text="Desempenho no aplicativo de delivery", font=dict(size=13), x=0.5),
                )
                st.plotly_chart(fig_app_chart, use_container_width=True, key=f"bar_app_{idx}")

        # ── SEÇÃO 4: WHATSAPP ─────────────────────────────────────────────────
        st.markdown("""
        <div class="section-divider">
          <span class="section-divider-icon">💬</span>
          <div>
            <div class="section-divider-title">Seção 4 — Atendimento via WhatsApp</div>
            <div class="section-divider-sub">Tipo de comunicação, tempo de resposta e qualidade</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        col_s4a, col_s4b, col_s4c = st.columns([1, 1, 2])

        if df_wpp is not None and idx < len(df_wpp):
            rw      = df_wpp.iloc[idx]
            tipo_v  = str(rw[WPP_TIPO]).strip()  if WPP_TIPO  else "—"
            tempo_v = str(rw[WPP_TEMPO]).strip()  if WPP_TEMPO else "—"
            cl2_v   = str(rw[WPP_CL]).strip()    if WPP_CL   else "—"
            si2_v   = str(rw[WPP_SI]).strip()    if WPP_SI   else "—"
            ra2_v   = str(rw[WPP_RA]).strip()    if WPP_RA   else "—"

            with col_s4a:
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">📋 Dados gerais</div>
                  <div class="info-row"><span class="info-key">Tipo</span><span>{tipo_v}</span></div>
                  <div class="info-row"><span class="info-key">Tempo resposta</span>{badge(tempo_v)}</div>
                  <div class="info-row"><span class="info-key">Score WPP</span><span style="color:{score_color(WS[idx])}">{stars(WS[idx])} {WS[idx]:.2f}</span></div>
                </div>
                """, unsafe_allow_html=True)

            with col_s4b:
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">🎯 Qualidade</div>
                  <div class="info-row"><span class="info-key">Clareza</span>{badge(cl2_v)}</div>
                  <div class="info-row"><span class="info-key">Simpatia</span>{badge(si2_v)}</div>
                  <div class="info-row"><span class="info-key">Rapidez</span>{badge(ra2_v)}</div>
                </div>
                """, unsafe_allow_html=True)

            with col_s4c:
                fig_wpp = go.Figure(go.Bar(
                    x=["Clareza", "Simpatia", "Rapidez"], y=[q2n(cl2_v), q2n(si2_v), q2n(ra2_v)],
                    marker_color=[QUAL_COLOR_MAP.get(cl2_v, GOLD), QUAL_COLOR_MAP.get(si2_v, GOLD), QUAL_COLOR_MAP.get(ra2_v, GOLD)],
                    text=[cl2_v, si2_v, ra2_v], textposition="outside", width=0.45,
                ))
                fig_wpp.update_layout(
                    height=220, margin=dict(l=10, r=10, t=30, b=10),
                    yaxis=dict(range=[0, 6.5]),
                    showlegend=False,
                    title=dict(text="Qualidade do atendimento via WhatsApp", font=dict(size=13), x=0.5),
                )
                st.plotly_chart(fig_wpp, use_container_width=True, key=f"bar_wpp_{idx}")

        # ── MINI RANKING POSICIONAMENTO ───────────────────────────────────────
        st.markdown('<div class="italy-stripe"></div>', unsafe_allow_html=True)
        
        fig_pos = go.Figure(go.Bar(
            x=pizzarias, y=TS,
            marker_color=[PALETTE[idx%len(PALETTE)] if j == idx else "#2d4a2d" for j in range(N)],
            text=[f"{v:.2f}" for v in TS], textposition="outside",
        ))
        fig_pos.add_hline(y=TS[idx], line_dash="dot", line_color=PALETTE[idx%len(PALETTE)])
        fig_pos.update_layout(
            height=260, margin=dict(l=10, r=10, t=20, b=40),
            yaxis=dict(range=[0, 5.8], title="Score total"),
            xaxis=dict(tickangle=20),
            showlegend=False,
        )
        st.plotly_chart(fig_pos, use_container_width=True, key=f"bar_pos_{idx}")

# ═════════════════════════════════════════════════════════════════════════════
# ABA COMPARATIVO GERAL
# ═════════════════════════════════════════════════════════════════════════════
with tabs[-1]:
    st.markdown("""
    <div class="piz-header">
      <div class="piz-name">📊 Comparativo Geral das Pizzarias</div>
      <div class="piz-sub">Análise completa entre as 8 pizzarias avaliadas</div>
    </div>
    """, unsafe_allow_html=True)

    melhor_i = TS.index(max(TS))
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("🥇 Melhor score", pizzarias[melhor_i], f"{TS[melhor_i]:.2f}/5")
    k2.metric("⚠️ Menor score", pizzarias[TS.index(min(TS))], f"{min(TS):.2f}/5")
    k3.metric("💰 Ticket médio", f"R$ {sum(precos)/len(precos):.2f}")
    k4.metric("🔺 Mais cara", pizzarias[precos.index(max(precos))], f"R$ {max(precos):.2f}")
    k5.metric("🔻 Mais barata", pizzarias[precos.index(min(precos))], f"R$ {min(precos):.2f}")

    st.markdown('<div class="italy-stripe"></div>', unsafe_allow_html=True)

    # ── ANÁLISE 1: Ranking geral ──────────────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">🏆</span>
      <div>
        <div class="section-divider-title">Análise 1 — Ranking Geral</div>
        <div class="section-divider-sub">Score composto ponderado: Pizza 35% · Ligação 25% · App 20% · WhatsApp 20%</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    sorted_idx = sorted(range(N), key=lambda x: TS[x])
    fig_rank = go.Figure()
    for label, scores_list, color, w in [("Pizza 35%", PS, "#28a745", 0.35), ("Ligação 25%", LS, "#ffc107", 0.25), ("App 20%", AS, "#17a2b8", 0.20), ("WhatsApp 20%", WS, "#fd7e14", 0.20)]:
        fig_rank.add_trace(go.Bar(name=label, x=[scores_list[i] * w for i in sorted_idx], y=[pizzarias[i] for i in sorted_idx], orientation='h', marker_color=color))
    
    fig_rank.update_layout(
        barmode='stack', height=380, margin=dict(l=10, r=20, t=20, b=30),
        xaxis=dict(range=[0, 5.5], title="Score composto"),
        legend=dict(orientation="h", y=1.08),
    )
    st.plotly_chart(fig_rank, use_container_width=True)

    # ── ANÁLISE 2: Radar 4 dimensões ──────────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">🕸️</span>
      <div>
        <div class="section-divider-title">Análise 2 — Radar das 4 Dimensões</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_r1, col_r2 = st.columns(2)
    with col_r1:
        fig_rad = go.Figure()
        for i in range(N):
            vals_r = [PS[i], LS[i], AS[i], WS[i]]
            fig_rad.add_trace(go.Scatterpolar(r=vals_r + [vals_r[0]], theta=["Pizza", "Ligação", "App", "WhatsApp", "Pizza"], fill='toself', name=pizzarias[i], line=dict(color=PALETTE[i%len(PALETTE)], width=2), fillcolor=hex_to_rgba(PALETTE[i%len(PALETTE)], 0.2)))
        fig_rad.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 5])),
            height=420, margin=dict(l=40, r=40, t=40, b=80),
            legend=dict(orientation="h", y=-0.2),
            title=dict(text="Todas as pizzarias — 4 dimensões", font=dict(size=13), x=0.5),
        )
        st.plotly_chart(fig_rad, use_container_width=True)

    with col_r2:
        heatmap_z = [[PS[i], LS[i], AS[i], WS[i], TS[i]] for i in range(N)]
        fig_heat = go.Figure(go.Heatmap(z=heatmap_z, x=["Pizza", "Ligação", "App", "WhatsApp", "Total"], y=pizzarias, colorscale=[[0, "#721c24"], [0.5, "#856404"], [1, "#155724"]], zmin=1, zmax=5, text=[[f"{v:.2f}" for v in row] for row in heatmap_z], texttemplate="%{text}"))
        fig_heat.update_layout(
            height=420, margin=dict(l=10, r=10, t=40, b=20),
            yaxis=dict(autorange="reversed"),
            title=dict(text="Heatmap de scores por dimensão", font=dict(size=13), x=0.5),
        )
        st.plotly_chart(fig_heat, use_container_width=True)

    # ── ANÁLISE 3: Critérios de pizza ─────────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">🍕</span>
      <div>
        <div class="section-divider-title">Análise 3 — Critérios de Qualidade da Pizza</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_p1, col_p2 = st.columns(2)
    with col_p1:
        fig_piz = go.Figure()
        for i in range(N):
            vals = []
            for c in PIZZA_QUALS:
                try: vals.append(float(df_pizza.iloc[i][c]))
                except: vals.append(0.0)
            fig_piz.add_trace(go.Bar(name=pizzarias[i], x=CRITERIOS_PIZZA, y=vals, marker_color=PALETTE[i%len(PALETTE)]))
        fig_piz.update_layout(
            barmode='group', height=360, margin=dict(l=10, r=10, t=20, b=60),
            yaxis=dict(range=[0, 6], title="Nota (1–5)"),
            xaxis=dict(tickangle=30),
            legend=dict(orientation="h", y=1.1, font=dict(size=9)),
            title=dict(text="Critérios por pizzaria", font=dict(size=13), x=0.5),
        )
        st.plotly_chart(fig_piz, use_container_width=True)

    with col_p2:
        medias_crit = []
        for c in PIZZA_QUALS:
            soma, count = 0, 0
            for j in range(N):
                try: soma += float(df_pizza.iloc[j][c]); count += 1
                except: pass
            medias_crit.append(soma/count if count > 0 else 0)

        fig_med = go.Figure(go.Bar(x=CRITERIOS_PIZZA, y=medias_crit, marker_color=[score_color(m) for m in medias_crit], text=[f"{v:.2f}" for v in medias_crit], textposition="outside"))
        fig_med.add_hline(y=3.0, line_dash="dot", line_color="#6c757d")
        fig_med.update_layout(
            height=360, margin=dict(l=10, r=10, t=20, b=60),
            yaxis=dict(range=[0, 6], title="Média geral"),
            xaxis=dict(tickangle=30), showlegend=False,
            title=dict(text="Média geral por critério", font=dict(size=13), x=0.5),
        )
        st.plotly_chart(fig_med, use_container_width=True)

    # ── ANÁLISE 4: Preço e custo-benefício ────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">💰</span>
      <div>
        <div class="section-divider-title">Análise 4 — Preço e Custo-Benefício</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_pb1, col_pb2 = st.columns(2)
    with col_pb1:
        fig_sc = go.Figure()
        for i in range(N):
            fig_sc.add_trace(go.Scatter(x=[precos[i]], y=[PS[i]], mode='markers+text', name=pizzarias[i], marker=dict(size=22, color=PALETTE[i%len(PALETTE)], line=dict(width=2, color='white')), text=[pizzarias[i][:10]], textposition='top center'))
        fig_sc.update_layout(
            height=320, margin=dict(l=10, r=10, t=20, b=30),
            xaxis=dict(title="Preço (R$)", range=[40, 75]),
            yaxis=dict(title="Score pizza", range=[1.5, 5.5]),
            showlegend=False, title=dict(text="Preço vs. qualidade da pizza", font=dict(size=13), x=0.5),
        )
        st.plotly_chart(fig_sc, use_container_width=True)

    with col_pb2:
        if df_lig is not None and LIG_CUSTO:
            custo_map  = {"Preço justo pela qualidade oferecida": 5, "Vale o preço cobrado": 4, "Podia ter melhor custo benefício": 3, "Não vale o preço": 1}
            custo_vals   = [custo_map.get(str(df_lig.iloc[i][LIG_CUSTO]).strip(), 3) for i in range(min(N, len(df_lig)))]
            custo_labels = [str(df_lig.iloc[i][LIG_CUSTO]).strip() for i in range(min(N, len(df_lig)))]
            
            fig_custo = go.Figure(go.Bar(x=custo_vals, y=pizzarias[:len(custo_vals)], orientation='h', marker_color=[score_color(v) for v in custo_vals], text=custo_labels, textposition='inside', insidetextanchor='middle'))
            fig_custo.update_layout(
                height=320, margin=dict(l=10, r=10, t=20, b=20),
                xaxis=dict(range=[0, 6], showticklabels=False),
                showlegend=False, title=dict(text="Percepção de custo-benefício (ligação)", font=dict(size=13), x=0.5),
            )
            st.plotly_chart(fig_custo, use_container_width=True)

    # ── ANÁLISE 5: Atendimento comparativo ────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">📞</span>
      <div>
        <div class="section-divider-title">Análise 5 — Atendimento: Ligação vs. WhatsApp</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_at1, col_at2 = st.columns(2)
    with col_at1:
        if df_lig is not None:
            fig_lig_c  = go.Figure()
            for j, col in enumerate([c for c in [LIG_CL, LIG_SI, LIG_RA] if c]):
                vals = [q2n(str(df_lig.iloc[i][col]).strip()) for i in range(min(N, len(df_lig)))]
                fig_lig_c.add_trace(go.Bar(name=["Clareza", "Simpatia", "Rapidez"][j], x=pizzarias[:len(vals)], y=vals, marker_color=[GREEN, GOLD, "#17a2b8"][j]))
            fig_lig_c.update_layout(
                barmode='group', height=320, margin=dict(l=10, r=10, t=20, b=50),
                yaxis=dict(range=[0, 6], title="Score (1–5)"),
                xaxis=dict(tickangle=30), legend=dict(orientation="h", y=1.1),
                title=dict(text="Qualidade do atendimento por ligação", font=dict(size=13), x=0.5),
            )
            st.plotly_chart(fig_lig_c, use_container_width=True)

    with col_at2:
        if df_wpp is not None:
            fig_wpp_c  = go.Figure()
            for j, col in enumerate([c for c in [WPP_CL, WPP_SI, WPP_RA] if c]):
                vals = [q2n(str(df_wpp.iloc[i][col]).strip()) for i in range(min(N, len(df_wpp)))]
                fig_wpp_c.add_trace(go.Bar(name=["Clareza", "Simpatia", "Rapidez"][j], x=pizzarias[:len(vals)], y=vals, marker_color=[GREEN, GOLD, "#fd7e14"][j]))
            fig_wpp_c.update_layout(
                barmode='group', height=320, margin=dict(l=10, r=10, t=20, b=50),
                yaxis=dict(range=[0, 6], title="Score (1–5)"),
                xaxis=dict(tickangle=30), legend=dict(orientation="h", y=1.1),
                title=dict(text="Qualidade do atendimento via WhatsApp", font=dict(size=13), x=0.5),
            )
            st.plotly_chart(fig_wpp_c, use_container_width=True)

    # ── ANÁLISE 6: App e presença digital ─────────────────────────────────────
    st.markdown("""
    <div class="section-divider">
      <span class="section-divider-icon">📱</span>
      <div>
        <div class="section-divider-title">Análise 6 — Presença Digital e Aplicativo</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_d1, col_d2, col_d3, col_d4 = st.columns(4)

    if df_app is not None and APP_NOTA and APP_ORG:
        with col_d1:
            notas_app = []
            for j in range(N):
                try: notas_app.append(float(df_app.iloc[j][APP_NOTA]))
                except: notas_app.append(0.0)
            fig_nota = go.Figure(go.Bar(x=pizzarias, y=notas_app, marker_color=PALETTE, text=notas_app, textposition="outside"))
            fig_nota.update_layout(
                height=260, margin=dict(l=5, r=5, t=30, b=60),
                yaxis=dict(range=[0, 6]), xaxis=dict(tickangle=45, tickfont=dict(size=9)),
                showlegend=False, title=dict(text="Nota no app", font=dict(size=12), x=0.5),
            )
            st.plotly_chart(fig_nota, use_container_width=True)

        with col_d2:
            org_app = []
            for j in range(N):
                try: org_app.append(float(df_app.iloc[j][APP_ORG]))
                except: org_app.append(0.0)
            fig_org = go.Figure(go.Bar(x=pizzarias, y=org_app, marker_color=["#17a2b8"] * N, text=org_app, textposition="outside"))
            fig_org.update_layout(
                height=260, margin=dict(l=5, r=5, t=30, b=60),
                yaxis=dict(range=[0, 6]), xaxis=dict(tickangle=45, tickfont=dict(size=9)),
                showlegend=False, title=dict(text="Organização do app", font=dict(size=12), x=0.5),
            )
            st.plotly_chart(fig_org, use_container_width=True)

    if df_wpp is not None:
        with col_d3:
            if WPP_TIPO:
                tc = df_wpp[WPP_TIPO].value_counts()
                fig_tipo = go.Figure(go.Pie(labels=tc.index.tolist(), values=tc.values.tolist(), marker_colors=[GREEN, GOLD, RED, "#17a2b8"], hole=0.45, textfont=dict(color="white")))
                fig_tipo.update_layout(height=260, margin=dict(l=0, r=0, t=20, b=10), legend=dict(orientation="h", y=-0.2), title=dict(text="Tipo de atend. WPP", font=dict(size=12), x=0.5))
                st.plotly_chart(fig_tipo, use_container_width=True)

        with col_d4:
            if WPP_TEMPO:
                tc2 = df_wpp[WPP_TEMPO].value_counts()
                tc2_clrs = {"Instântaneo": GREEN, "Até 5 minutos": GOLD, "Mais de 10 minutos": RED}
                fig_tempo = go.Figure(go.Pie(labels=tc2.index.tolist(), values=tc2.values.tolist(), marker_colors=[tc2_clrs.get(l, "#6c757d") for l in tc2.index], hole=0.45, textfont=dict(color="white")))
                fig_tempo.update_layout(height=260, margin=dict(l=0, r=0, t=20, b=10), legend=dict(orientation="h", y=-0.2), title=dict(text="Tempo de resposta WPP", font=dict(size=12), x=0.5))
                st.plotly_chart(fig_tempo, use_container_width=True)