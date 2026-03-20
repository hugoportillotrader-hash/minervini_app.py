"""
Scanner Minervini — VCP + Pocket Pivot
BYMA (Acciones + CEDEARs)
App Streamlit · data912.com + yfinance

pip install streamlit yfinance pandas numpy requests plotly
streamlit run minervini_app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import requests
import time
from datetime import datetime, timedelta
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Minervini Scanner — BYMA",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }
.stApp { background: #080C14; }
.main .block-container { padding: 1.5rem 2rem; max-width: 1440px; }

/* ── HEADER ── */
.hero { padding: 24px 0 16px; }
.hero-eyebrow { font-family: 'JetBrains Mono', monospace; font-size: 10px;
  color: #1E6FD9; letter-spacing: .2em; text-transform: uppercase; margin-bottom: 6px; }
.hero-title { font-size: 32px; font-weight: 700; color: #F0F4FF;
  letter-spacing: -.03em; line-height: 1.1; margin-bottom: 4px; }
.hero-title span { color: #1E6FD9; }
.hero-sub { font-size: 13px; color: #3A4560; font-weight: 400; }

/* ── METRIC CARDS ── */
.kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 16px 0; }
.kpi { background: #0D1220; border: 1px solid #141C2E; border-radius: 8px; padding: 14px 16px; }
.kpi-label { font-family: 'JetBrains Mono', monospace; font-size: 9px; color: #2A3550;
  text-transform: uppercase; letter-spacing: .15em; margin-bottom: 6px; }
.kpi-val { font-size: 28px; font-weight: 700; color: #F0F4FF; line-height: 1; font-family: 'JetBrains Mono', monospace; }
.kpi-val.blue { color: #1E6FD9; }
.kpi-val.green { color: #00C896; }
.kpi-val.amber { color: #F5A623; }
.kpi-val.red { color: #FF4757; }

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
  background: #080C14; border-bottom: 1px solid #141C2E; gap: 0; }
.stTabs [data-baseweb="tab"] {
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  letter-spacing: .08em; color: #2A3550; padding: 10px 22px;
  border-bottom: 2px solid transparent; }
.stTabs [aria-selected="true"] {
  color: #F0F4FF !important; border-bottom: 2px solid #1E6FD9 !important;
  background: transparent !important; }

/* ── TABLES ── */
.mtbl { width:100%; border-collapse:collapse; font-family:'JetBrains Mono',monospace; font-size:12px; }
.mtbl th { background:#0D1220; color:#2A3550; font-size:9px; letter-spacing:.12em;
  text-transform:uppercase; padding:8px 12px; text-align:right;
  border-bottom:1px solid #141C2E; font-weight:500; }
.mtbl th:first-child { text-align:left; }
.mtbl td { padding:9px 12px; text-align:right; border-bottom:1px solid #0D1220; color:#8895B0; }
.mtbl td:first-child { text-align:left; }
.mtbl tr:hover td { background:#0D1220; }

/* ── BADGES ── */
.badge { font-family:'JetBrains Mono',monospace; font-size:9px; padding:3px 8px;
  border-radius:3px; font-weight:600; letter-spacing:.08em; }
.b-vcp  { background:#0A1E3D; color:#1E6FD9; border:1px solid #1E3A6E; }
.b-pp   { background:#0A2D1E; color:#00C896; border:1px solid #0F5038; }
.b-both { background:#2D1A0A; color:#F5A623; border:1px solid #5A3310; }
.b-weak { background:#141C2E; color:#3A4560; border:1px solid #1E2840; }

/* ── CRITERIA CHECKLIST ── */
.check-grid { display:grid; grid-template-columns:1fr 1fr; gap:6px; margin:8px 0; }
.check-item { font-family:'JetBrains Mono',monospace; font-size:11px;
  padding:6px 10px; border-radius:4px; display:flex; align-items:center; gap:8px; }
.check-item.pass { background:#0A2D1E; color:#00C896; border:1px solid #0F5038; }
.check-item.fail { background:#1A0D0D; color:#FF4757; border:1px solid #3D1515; }
.check-item.warn { background:#1A1200; color:#F5A623; border:1px solid #3D2E00; }

/* ── SIDEBAR ── */
section[data-testid="stSidebar"] { background:#080C14; border-right:1px solid #0D1220; }
section[data-testid="stSidebar"] label {
  font-family:'JetBrains Mono',monospace; font-size:10px;
  color:#2A3550; text-transform:uppercase; letter-spacing:.1em; }
.stButton > button {
  font-family:'JetBrains Mono',monospace; font-size:11px; letter-spacing:.1em;
  text-transform:uppercase; background:#1E6FD9; color:#fff; border:none;
  border-radius:4px; padding:10px 20px; font-weight:600; width:100%; }
.stButton > button:hover { background:#2A80F0; }

/* ── SIGNAL CARD ── */
.sig-card { background:#0D1220; border:1px solid #141C2E; border-radius:8px;
  padding:14px 16px; margin-bottom:8px; }
.sig-card.vcp  { border-left:3px solid #1E6FD9; }
.sig-card.pp   { border-left:3px solid #00C896; }
.sig-card.both { border-left:3px solid #F5A623; }
.sig-ticker { font-size:16px; font-weight:700; color:#F0F4FF; font-family:'JetBrains Mono',monospace; }
.sig-meta { font-size:11px; color:#3A4560; margin-top:2px; }
.sig-stats { display:grid; grid-template-columns:repeat(5,1fr); gap:8px; margin-top:10px; }
.sig-stat { text-align:center; }
.sig-stat-val { font-family:'JetBrains Mono',monospace; font-size:13px; font-weight:600; color:#F0F4FF; }
.sig-stat-lbl { font-size:9px; color:#2A3550; text-transform:uppercase; letter-spacing:.1em; }

.section-hdr { font-family:'JetBrains Mono',monospace; font-size:9px; color:#2A3550;
  text-transform:uppercase; letter-spacing:.2em; border-bottom:1px solid #0D1220;
  padding-bottom:6px; margin:20px 0 12px; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  UNIVERSO
# ─────────────────────────────────────────────
ACCIONES = [
    "GGAL","YPFD","PAMP","BMA","BBAR","ALUA","TXAR","COME","CEPU",
    "CRES","EDN","HARG","LOMA","MIRG","SUPV","TECO2","TGNO4","TGSU2",
    "VALO","VIST","BYMA","DOME","TRAN","IRSA","BOLT","SEMI","AGRO",
    "AUSO","BHIP","CAPX","CECO2","GCLA","GBAN","INTR","LEDE","METR",
    "MOLI","MORI","PGRD","CARC","FERR","GARO","GRIM",
]

CEDEARS_50 = [
    # Tech
    "AAPL","MSFT","GOOGL","AMZN","NVDA","META","TSLA","AMD","INTC","QCOM",
    "ADBE","CRM","ORCL","IBM","CSCO","TXN","AVGO","MU","NFLX","PYPL",
    # Finanzas
    "JPM","BAC","GS","MS","V","MA","AXP","BLK","BRKB","C",
    # Consumo / Retail
    "WMT","COST","HD","NKE","MCD","KO","PEP","PG","SBUX","TGT",
    # Salud
    "JNJ","PFE","LLY","ABBV","MRK",
    # ETFs y commodities
    "SPY","QQQ","GLD","SLV","XOM",
    # LATAM
    "MELI","GLOB",
    # Extra demandados en BYMA
    "UBER","SPOT",
]


# ─────────────────────────────────────────────
#  DESCARGA DE DATOS
# ─────────────────────────────────────────────
BASE_912 = "https://data912.com"

def probe_912(path, params=None):
    try:
        r = requests.get(f"{BASE_912}{path}",
                         headers={"Accept":"application/json","User-Agent":"minervini-scanner/1.0"},
                         params=params, timeout=8)
        if r.status_code == 200:
            return r.json()
    except: pass
    return None

def get_hist_912(ticker, dias=130):
    hasta = datetime.now().strftime("%Y-%m-%d")
    desde = (datetime.now() - timedelta(days=dias+15)).strftime("%Y-%m-%d")
    for ep in [f"/historical/arg/stocks/{ticker}",
               f"/historical/arg/cedears/{ticker}",
               f"/historical/{ticker}"]:
        data = probe_912(ep, {"from": desde, "to": hasta})
        if data: return data
    return None

@st.cache_data(ttl=900, show_spinner=False)
def descargar(ticker, tipo="acc", dias=130):
    # data912
    data = get_hist_912(ticker, dias)
    if data:
        try:
            df = pd.DataFrame(data if isinstance(data, list) else data.get("data", data))
            if not df.empty:
                col_map = {}
                for c in df.columns:
                    cl = c.lower()
                    if cl in ("date","fecha","fechahora","time","datetime"):  col_map[c]="fecha"
                    elif cl in ("close","ultimo","last","c","cierre"):        col_map[c]="close"
                    elif cl in ("high","maximo","max","h","alto"):            col_map[c]="high"
                    elif cl in ("low","minimo","min","l","bajo"):             col_map[c]="low"
                    elif cl in ("volume","volumen","vol","v","cantidad"):     col_map[c]="volume"
                df = df.rename(columns=col_map)
                if "fecha" in df.columns and "close" in df.columns:
                    df["fecha"]  = pd.to_datetime(df["fecha"], errors="coerce")
                    df["close"]  = pd.to_numeric(df["close"], errors="coerce")
                    df = df.dropna(subset=["fecha","close"]).sort_values("fecha")
                    if len(df) >= 30:
                        for col in ("high","low"):
                            if col not in df.columns: df[col] = df["close"]
                        if "volume" not in df.columns: df["volume"] = np.nan
                        return df.reset_index(drop=True)
        except: pass

    # yfinance .BA
    try:
        df = yf.download(f"{ticker}.BA", period=f"{dias}d", interval="1d",
                         progress=False, auto_adjust=True)
        if not df.empty and len(df) >= 30:
            df = df.reset_index()
            df.columns = [c[0] if isinstance(c, tuple) else c for c in df.columns]
            df = df.rename(columns={"Date":"fecha","Close":"close",
                                    "High":"high","Low":"low","Volume":"volume"})
            df["close"] = pd.to_numeric(df["close"], errors="coerce")
            df = df.dropna(subset=["close"]).sort_values("fecha").reset_index(drop=True)
            return df[["fecha","close","high","low","volume"]]
    except: pass
    return None


# ─────────────────────────────────────────────
#  INDICADORES BASE
# ─────────────────────────────────────────────
def sma(arr, n):
    if len(arr) < n: return np.nan
    return float(np.mean(arr[-n:]))

def sma_series(arr, n):
    return np.array([np.mean(arr[max(0,i-n+1):i+1]) if i >= n-1 else np.nan
                     for i in range(len(arr))])

def slope_positive(arr, n=20):
    """¿La MM tiene pendiente positiva en los últimos N días?"""
    if len(arr) < n: return False
    s = sma_series(arr, n)
    valid = s[~np.isnan(s)]
    if len(valid) < 5: return False
    return float(valid[-1]) > float(valid[-5])


# ─────────────────────────────────────────────
#  TREND TEMPLATE (Minervini SEPA)
# ─────────────────────────────────────────────
def trend_template(closes):
    """
    Verifica el Trend Template completo de Minervini:
    1. Precio > MM50 > MM150 > MM200
    2. MM200 con pendiente positiva (último mes)
    3. Precio dentro del 25% del máximo de 52 semanas
    4. Precio al menos 25% por encima del mínimo de 52 semanas
    Retorna dict con cada condición y score global.
    """
    c = closes
    if len(c) < 200:
        return None

    precio  = c[-1]
    mm50    = sma(c, 50)
    mm150   = sma(c, 150)
    mm200   = sma(c, 200)
    max52   = np.max(c[-252:]) if len(c) >= 252 else np.max(c)
    min52   = np.min(c[-252:]) if len(c) >= 252 else np.min(c)
    mm200_ok = slope_positive(c, 200)

    c1 = precio  > mm50   # precio sobre MM50
    c2 = mm50    > mm150  # MM50 sobre MM150
    c3 = mm150   > mm200  # MM150 sobre MM200
    c4 = mm200_ok         # MM200 subiendo
    c5 = precio  >= max52 * 0.75  # dentro del 25% del máximo 52w
    c6 = precio  >= min52 * 1.25  # al menos 25% sobre el mínimo 52w

    checks = [c1, c2, c3, c4, c5, c6]
    score  = sum(checks)
    stage2 = all([c1, c2, c3, c4])  # condición mínima de Stage 2

    pct_from_high = round((max52 - precio) / max52 * 100, 1)
    pct_from_low  = round((precio - min52) / min52 * 100, 1)

    return dict(
        precio=round(precio, 2),
        mm50=round(mm50, 2), mm150=round(mm150, 2), mm200=round(mm200, 2),
        max52=round(max52, 2), min52=round(min52, 2),
        c1=c1, c2=c2, c3=c3, c4=c4, c5=c5, c6=c6,
        score=score, stage2=stage2,
        pct_from_high=pct_from_high,
        pct_from_low=pct_from_low,
    )


# ─────────────────────────────────────────────
#  VCP DETECTOR
# ─────────────────────────────────────────────
def detectar_vcp(closes, volumes, ventana=60):
    """
    Detecta VCP: serie de contracciones progresivamente más chicas
    con volumen decreciente. Busca las últimas 3-5 contracciones
    dentro de los últimos `ventana` días.

    Retorna dict con:
    - vcp_detectado: bool
    - contracciones: lista de % de cada pullback
    - vol_seco: si el volumen está por debajo del promedio
    - pivot: precio pivot (máximo del último segmento)
    - tight_pct: rango del último 7% de días (cuán apretado está)
    - score_vcp: 0-100
    """
    c = closes[-ventana:] if len(closes) >= ventana else closes
    v = volumes[-ventana:] if volumes is not None and len(volumes) >= ventana else None
    n = len(c)
    if n < 20:
        return dict(vcp_detectado=False, contracciones=[], vol_seco=False,
                    pivot=None, tight_pct=None, score_vcp=0)

    # Detectar swings: máximos y mínimos locales
    swings = []
    for i in range(2, n-2):
        if c[i] > c[i-1] and c[i] > c[i-2] and c[i] > c[i+1] and c[i] > c[i+2]:
            swings.append(("H", i, c[i]))
        elif c[i] < c[i-1] and c[i] < c[i-2] and c[i] < c[i+1] and c[i] < c[i+2]:
            swings.append(("L", i, c[i]))

    # Extraer pullbacks (H→L pares)
    pullbacks = []
    prev_h = None
    for tipo, idx, precio in swings:
        if tipo == "H":
            prev_h = (idx, precio)
        elif tipo == "L" and prev_h is not None:
            pct_caida = (prev_h[1] - precio) / prev_h[1] * 100
            pullbacks.append({
                "h_idx": prev_h[0], "h_precio": prev_h[1],
                "l_idx": idx, "l_precio": precio,
                "caida_pct": round(pct_caida, 1),
            })

    if len(pullbacks) < 2:
        return dict(vcp_detectado=False, contracciones=[], vol_seco=False,
                    pivot=None, tight_pct=None, score_vcp=0)

    # Tomar los últimos 3-5 pullbacks
    recientes = pullbacks[-5:]
    caidas = [p["caida_pct"] for p in recientes]

    # Verificar contracción progresiva
    contracciones_ok = all(caidas[i] > caidas[i+1] for i in range(len(caidas)-1))
    # Verificar que la última caída sea < 10% (tight)
    ultima_caida_ok = caidas[-1] < 10.0 if caidas else False
    # Verificar que haya al menos 2+ contracciones
    suficientes = len(caidas) >= 2

    # Pivot: máximo del último pullback
    ultimo_h = recientes[-1]["h_precio"] if recientes else c[-1]

    # Tightness: rango de los últimos 10 días vs promedio histórico
    rango_reciente = (np.max(c[-10:]) - np.min(c[-10:])) / np.mean(c[-10:]) * 100
    rango_historico = (np.max(c[-40:-10]) - np.min(c[-40:-10])) / np.mean(c[-40:-10]) * 100 if len(c) >= 40 else rango_reciente * 2
    tight_ok = rango_reciente < rango_historico * 0.5

    # Volumen seco
    vol_seco = False
    if v is not None and not np.all(np.isnan(v)):
        vol_valid = v[~np.isnan(v)]
        if len(vol_valid) >= 15:
            vol_reciente = np.nanmean(v[-10:])
            vol_historico = np.nanmean(v[-40:-10]) if len(v) >= 40 else np.nanmean(vol_valid)
            vol_seco = vol_reciente < vol_historico * 0.75

    # Score VCP
    score = 0
    if contracciones_ok:  score += 35
    if ultima_caida_ok:   score += 20
    if suficientes:       score += 15
    if tight_ok:          score += 20
    if vol_seco:          score += 10

    vcp = contracciones_ok and suficientes and ultima_caida_ok

    return dict(
        vcp_detectado=vcp,
        contracciones=caidas,
        vol_seco=vol_seco,
        pivot=round(float(ultimo_h), 2),
        tight_pct=round(rango_reciente, 1),
        score_vcp=score,
    )


# ─────────────────────────────────────────────
#  POCKET PIVOT DETECTOR
# ─────────────────────────────────────────────
def detectar_pocket_pivot(closes, volumes, highs, lows):
    """
    Pocket Pivot (Kacher & Morales / Minervini):
    Un día alcista cuyo volumen supera el MAYOR volumen bajista
    de los últimos 10 días de trading.
    También verifica que el precio esté cerca de MM10 o MM50 (soporte).

    Retorna dict con si hay pocket pivot activo (hoy o últimas 3 ruedas).
    """
    if volumes is None or len(closes) < 15:
        return dict(pp_detectado=False, pp_dias_atras=None,
                    vol_relativo=None, score_pp=0)

    c, v, h, l = closes, volumes, highs, lows
    n = len(c)
    mm10 = sma_series(c, 10)
    mm50 = sma_series(c, 50)

    resultados = []

    # Buscar en los últimos 5 días
    for i in range(max(11, n-5), n):
        # Día alcista
        if c[i] <= c[i-1]:
            continue
        if np.isnan(v[i]) or v[i] == 0:
            continue

        # Máximo volumen bajista en los 10 días anteriores
        vol_bajistas = []
        for j in range(i-10, i):
            if j >= 0 and c[j] < c[j-1] and not np.isnan(v[j]):
                vol_bajistas.append(v[j])

        if not vol_bajistas:
            continue

        max_vol_bajista = max(vol_bajistas)

        # Condición principal del Pocket Pivot
        if v[i] > max_vol_bajista:
            # ¿Está cerca de MM10 o MM50?
            cerca_mm = False
            precio = c[i]
            if not np.isnan(mm10[i]):
                cerca_mm = abs(precio - mm10[i]) / mm10[i] * 100 < 3.0
            if not cerca_mm and not np.isnan(mm50[i]):
                cerca_mm = abs(precio - mm50[i]) / mm50[i] * 100 < 3.0

            vol_relativo = round(v[i] / max_vol_bajista, 2)
            dias_atras   = n - 1 - i

            score_pp = 0
            score_pp += 50  # base: condición de volumen cumplida
            if cerca_mm:     score_pp += 30
            if vol_relativo > 1.5: score_pp += 20

            resultados.append(dict(
                dia_idx=i, dias_atras=dias_atras,
                vol_relativo=vol_relativo,
                cerca_mm=cerca_mm,
                score_pp=score_pp,
            ))

    if not resultados:
        return dict(pp_detectado=False, pp_dias_atras=None,
                    vol_relativo=None, score_pp=0)

    # Tomar el más reciente y con mejor score
    mejor = max(resultados, key=lambda x: (-x["dias_atras"], x["score_pp"]))

    return dict(
        pp_detectado=True,
        pp_dias_atras=mejor["dias_atras"],
        vol_relativo=mejor["vol_relativo"],
        cerca_mm=mejor["cerca_mm"],
        score_pp=mejor["score_pp"],
    )


# ─────────────────────────────────────────────
#  ANÁLISIS COMPLETO
# ─────────────────────────────────────────────
def analizar_minervini(ticker, tipo="acc"):
    df = descargar(ticker, tipo, dias=130)
    if df is None or len(df) < 50:
        return None

    closes  = df["close"].values.astype(float)
    highs   = df["high"].values.astype(float) if "high" in df else closes
    lows    = df["low"].values.astype(float)  if "low"  in df else closes
    volumes = df["volume"].values.astype(float) if "volume" in df else None

    tt   = trend_template(closes)
    if tt is None:
        return None

    vcp  = detectar_vcp(closes, volumes)
    pp   = detectar_pocket_pivot(closes, volumes, highs, lows)

    var_dia = round((closes[-1]-closes[-2])/closes[-2]*100, 2) if len(closes)>1 else 0
    vol_avg = round(float(np.nanmean(volumes[-20:])), 0) if volumes is not None else None

    # Señal combinada
    if vcp["vcp_detectado"] and pp["pp_detectado"]:
        señal = "both"
    elif vcp["vcp_detectado"]:
        señal = "vcp"
    elif pp["pp_detectado"]:
        señal = "pp"
    else:
        señal = "none"

    # Score total
    score_total = 0
    score_total += tt["score"] * 8          # hasta 48 puntos (trend)
    score_total += vcp["score_vcp"] * 0.3   # hasta 30 puntos (vcp)
    score_total += pp["score_pp"] * 0.22    # hasta 22 puntos (pp)
    score_total = round(min(score_total, 100))

    return dict(
        ticker=ticker, tipo=tipo,
        precio=tt["precio"], var_dia=var_dia,
        mm50=tt["mm50"], mm150=tt["mm150"], mm200=tt["mm200"],
        pct_from_high=tt["pct_from_high"],
        stage2=tt["stage2"], tt_score=tt["score"],
        tt_checks=dict(c1=tt["c1"],c2=tt["c2"],c3=tt["c3"],
                       c4=tt["c4"],c5=tt["c5"],c6=tt["c6"]),
        vcp_detectado=vcp["vcp_detectado"],
        vcp_contracciones=vcp["contracciones"],
        vcp_vol_seco=vcp["vol_seco"],
        vcp_pivot=vcp["pivot"],
        vcp_tight=vcp["tight_pct"],
        vcp_score=vcp["score_vcp"],
        pp_detectado=pp["pp_detectado"],
        pp_dias_atras=pp["pp_dias_atras"],
        pp_vol_rel=pp["vol_relativo"],
        pp_cerca_mm=pp.get("cerca_mm", False),
        pp_score=pp["score_pp"],
        señal=señal,
        score_total=score_total,
        vol_avg=vol_avg,
        closes=closes[-60:].tolist(),
        fechas=[str(d.date()) for d in df["fecha"].tail(60)],
    )


# ─────────────────────────────────────────────
#  HELPERS DISPLAY
# ─────────────────────────────────────────────
def señal_badge(s):
    if s == "both": return "<span class='badge b-both'>VCP + PP</span>"
    if s == "vcp":  return "<span class='badge b-vcp'>VCP</span>"
    if s == "pp":   return "<span class='badge b-pp'>POCKET PIVOT</span>"
    return "<span class='badge b-weak'>SIN SEÑAL</span>"

def tt_bar(score):
    pct = score / 6 * 100
    col = "#00C896" if score >= 5 else "#F5A623" if score >= 3 else "#FF4757"
    return (f"<div style='background:#141C2E;border-radius:3px;height:4px;margin-top:4px'>"
            f"<div style='width:{pct:.0f}%;height:100%;background:{col};border-radius:3px'></div></div>"
            f"<span style='font-family:JetBrains Mono,monospace;font-size:9px;color:{col}'>"
            f"TT {score}/6</span>")

def mini_chart_minervini(a):
    closes = a.get("closes", [])
    fechas = a.get("fechas", [])
    if len(closes) < 10: return None

    mm50_v  = sma_series(np.array(closes), 50)
    mm200_v = sma_series(np.array(closes), min(200, len(closes)))

    fig = go.Figure()
    # Precio
    col = "#1E6FD9" if closes[-1] >= closes[0] else "#FF4757"
    fig.add_trace(go.Scatter(x=fechas, y=closes, mode="lines",
        line=dict(color=col, width=1.5), showlegend=False))
    # MM50
    fig.add_trace(go.Scatter(x=fechas, y=mm50_v, mode="lines",
        line=dict(color="#F5A623", width=1, dash="dot"), showlegend=False))
    # MM200
    fig.add_trace(go.Scatter(x=fechas, y=mm200_v, mode="lines",
        line=dict(color="#3A4560", width=1), showlegend=False))
    # Pivot
    if a.get("vcp_pivot"):
        fig.add_hline(y=a["vcp_pivot"], line_color="#00C896",
                      line_dash="dash", line_width=1, opacity=0.6)

    fig.update_layout(
        margin=dict(l=0,r=0,t=0,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=True, gridcolor="#0D1220", showticklabels=True,
                   zeroline=False, tickfont=dict(color="#3A4560", size=9)),
        height=160,
    )
    return fig


def render_tabla(activos):
    if not activos:
        return "<p style='font-family:JetBrains Mono,monospace;color:#2A3550;font-size:12px'>Sin activos.</p>"
    filas = ""
    for a in activos:
        dc = "#00C896" if a["var_dia"] >= 0 else "#FF4757"
        tc = "#00C896" if a["tt_score"] >= 5 else "#F5A623" if a["tt_score"] >= 3 else "#FF4757"
        contr = " → ".join([f"{x:.0f}%" for x in (a["vcp_contracciones"] or [])[-3:]])
        filas += f"""<tr>
          <td><b style='color:#F0F4FF;font-size:13px'>{a['ticker']}</b>
            <br><span style='font-size:9px;color:#2A3550'>{'CEDEAR'if a['tipo']=='ced'else'ACC'}</span></td>
          <td>${a['precio']:,.2f}</td>
          <td><span style='color:{dc}'>{'+'if a['var_dia']>=0 else ''}{a['var_dia']:.1f}%</span></td>
          <td><span style='color:{tc}'>{a['tt_score']}/6</span></td>
          <td>{'✓'if a['stage2'] else '✗'}</td>
          <td>{señal_badge(a['señal'])}</td>
          <td>{contr if contr else '—'}</td>
          <td>{a['vcp_pivot'] and f'${a["vcp_pivot"]:,.2f}' or '—'}</td>
          <td>{a['pp_vol_rel'] and f'{a["pp_vol_rel"]:.1f}×' or '—'}</td>
          <td><b style='color:#F0F4FF'>{a['score_total']}</b></td>
        </tr>"""
    return f"""<table class='mtbl'><thead><tr>
      <th>Ticker</th><th>Precio</th><th>Día%</th>
      <th>TT</th><th>Stage2</th><th>Señal</th>
      <th>Contracciones VCP</th><th>Pivot</th><th>Vol PP</th><th>Score</th>
    </tr></thead><tbody>{filas}</tbody></table>"""


def render_checklist_tt(checks):
    labels = {
        "c1": "Precio > MM50",
        "c2": "MM50 > MM150",
        "c3": "MM150 > MM200",
        "c4": "MM200 con pendiente ↑",
        "c5": "Precio dentro 25% del máximo 52w",
        "c6": "Precio 25%+ sobre mínimo 52w",
    }
    html = "<div class='check-grid'>"
    for k, lbl in labels.items():
        cls = "pass" if checks.get(k) else "fail"
        ico = "✓" if checks.get(k) else "✗"
        html += f"<div class='check-item {cls}'><span>{ico}</span>{lbl}</div>"
    html += "</div>"
    return html


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""<div style='font-family:JetBrains Mono,monospace;font-size:10px;
    color:#1E6FD9;letter-spacing:.2em;text-transform:uppercase;margin-bottom:20px'>
    🚀 MINERVINI SCANNER</div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-hdr'>Universo</div>", unsafe_allow_html=True)
    inc_acc = st.checkbox("Acciones locales", value=True)
    inc_ced = st.checkbox("CEDEARs (Top 50)", value=True)

    st.markdown("<div class='section-hdr'>Filtros de señal</div>", unsafe_allow_html=True)
    solo_stage2   = st.checkbox("Solo Stage 2 confirmado", value=False)
    solo_con_señal= st.checkbox("Solo con VCP o Pocket Pivot", value=True)
    tt_min        = st.slider("TT score mínimo (0–6)", 0, 6, 3, 1)
    score_min     = st.slider("Score total mínimo", 0, 100, 40, 5)

    st.markdown("<div class='section-hdr'>Custom tickers</div>", unsafe_allow_html=True)
    custom_raw = st.text_area("Tickers adicionales (uno por línea)",
                              placeholder="GGAL\nNVDA\nMELI",
                              height=90, label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    run = st.button("ESCANEAR AHORA")

    st.markdown(f"""<div style='font-family:JetBrains Mono,monospace;font-size:9px;
    color:#2A3550;margin-top:12px;text-align:right'>
    <span style='color:#00C896'>●</span> data912 + yfinance<br>
    {datetime.now().strftime('%H:%M:%S')} ART</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown("""<div class='hero'>
  <div class='hero-eyebrow'>BYMA · Momentum · Setup Scanner</div>
  <div class='hero-title'>Minervini <span>BYMA</span></div>
  <div class='hero-sub'>VCP — Volatility Contraction Pattern · Pocket Pivot · Trend Template · Stage 2</div>
</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  ESTADO DE SESIÓN
# ─────────────────────────────────────────────
if "resultados_m" not in st.session_state:
    st.session_state.resultados_m = []
if "ultimo_scan_m" not in st.session_state:
    st.session_state.ultimo_scan_m = None


# ─────────────────────────────────────────────
#  ESCANEO
# ─────────────────────────────────────────────
if run:
    tickers = []
    if inc_acc: tickers += [(t,"acc") for t in ACCIONES]
    if inc_ced: tickers += [(t,"ced") for t in CEDEARS_50]
    if custom_raw.strip():
        for line in custom_raw.strip().split("\n"):
            t = line.strip().upper()
            if t:
                tipo = "ced" if t in CEDEARS_50 else "acc"
                if (t, tipo) not in tickers:
                    tickers.append((t, tipo))

    total = len(tickers)
    prog = st.progress(0, text=f"Analizando 0/{total}...")
    resultados = []

    for i, (ticker, tipo) in enumerate(tickers):
        prog.progress((i+1)/total, text=f"Analizando {ticker}... ({i+1}/{total})")
        r = analizar_minervini(ticker, tipo)
        if r: resultados.append(r)
        time.sleep(0.12)

    prog.empty()
    st.session_state.resultados_m = resultados
    st.session_state.ultimo_scan_m = datetime.now()
    st.rerun()


# ─────────────────────────────────────────────
#  FILTRAR Y CLASIFICAR
# ─────────────────────────────────────────────
res = st.session_state.resultados_m

def filtrar(activos):
    f = [a for a in activos if a["tt_score"] >= tt_min and a["score_total"] >= score_min]
    if solo_stage2:    f = [a for a in f if a["stage2"]]
    if solo_con_señal: f = [a for a in f if a["señal"] != "none"]
    return sorted(f, key=lambda x: x["score_total"], reverse=True)

todos_filtrados = filtrar(res)
vcp_list  = [a for a in todos_filtrados if a["señal"] in ("vcp","both")]
pp_list   = [a for a in todos_filtrados if a["señal"] in ("pp","both")]
both_list = [a for a in todos_filtrados if a["señal"] == "both"]
obs_list  = [a for a in todos_filtrados if a["señal"] == "none" and a["tt_score"] >= 4]


# ─────────────────────────────────────────────
#  KPIs
# ─────────────────────────────────────────────
if res:
    st.markdown(f"""<div class='kpi-grid'>
      <div class='kpi'><div class='kpi-label'>Escaneados</div>
        <div class='kpi-val'>{len(res)}</div></div>
      <div class='kpi'><div class='kpi-label'>VCP detectados</div>
        <div class='kpi-val blue'>{len(vcp_list)}</div></div>
      <div class='kpi'><div class='kpi-label'>Pocket Pivots</div>
        <div class='kpi-val green'>{len(pp_list)}</div></div>
      <div class='kpi'><div class='kpi-label'>VCP + PP (ambos)</div>
        <div class='kpi-val amber'>{len(both_list)}</div></div>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div style='padding:60px 0;text-align:center;
      font-family:JetBrains Mono,monospace;color:#2A3550;font-size:13px'>
      Presioná ESCANEAR AHORA en el sidebar para analizar el mercado.</div>""",
      unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    f"🔵 VCP  ({len(vcp_list)})",
    f"🟢 POCKET PIVOT  ({len(pp_list)})",
    f"🟡 VCP + PP  ({len(both_list)})",
    f"⚪ EN OBSERVACIÓN  ({len(obs_list)})",
    "🔍 FICHA TICKER",
])


def render_tab_activos(activos, titulo_vacio="Sin activos con los filtros actuales."):
    if not activos:
        if not res:
            st.markdown("<p style='font-family:JetBrains Mono,monospace;color:#2A3550;"
                        "font-size:12px;padding:30px 0'>Presioná ESCANEAR AHORA primero.</p>",
                        unsafe_allow_html=True)
        else:
            st.markdown(f"<p style='font-family:JetBrains Mono,monospace;color:#2A3550;"
                        f"font-size:12px;padding:20px 0'>{titulo_vacio}</p>",
                        unsafe_allow_html=True)
        return

    st.markdown(render_tabla(activos), unsafe_allow_html=True)

    st.markdown("<div class='section-hdr' style='margin-top:24px'>Detalle por activo</div>",
                unsafe_allow_html=True)

    for a in activos:
        señal_txt = {"vcp":"VCP","pp":"Pocket Pivot","both":"VCP + PP","none":"—"}.get(a["señal"],"")
        header = (f"{'🔵'if a['señal']=='vcp' else '🟢'if a['señal']=='pp' else '🟡'}  "
                  f"{a['ticker']}  ·  {señal_txt}  ·  "
                  f"TT {a['tt_score']}/6  ·  Score {a['score_total']}  ·  "
                  f"${a['precio']:,.2f}  ·  {a['pct_from_high']:.1f}% desde máx.")

        with st.expander(header, expanded=(a["score_total"] >= 70)):
            col_chart, col_info = st.columns([2, 1])

            with col_chart:
                fig = mini_chart_minervini(a)
                if fig:
                    st.markdown("<div style='font-family:JetBrains Mono,monospace;"
                                "font-size:9px;color:#2A3550;text-transform:uppercase;"
                                f"letter-spacing:.1em;margin-bottom:4px'>"
                                f"60 ruedas · MM50 (naranja) · MM200 (gris) · Pivot (verde)</div>",
                                unsafe_allow_html=True)
                    st.plotly_chart(fig, use_container_width=True,
                                    config={"displayModeBar": False})

            with col_info:
                st.markdown("<div style='font-family:JetBrains Mono,monospace;"
                            "font-size:10px;color:#2A3550;text-transform:uppercase;"
                            "letter-spacing:.1em;margin-bottom:8px'>Trend Template</div>",
                            unsafe_allow_html=True)
                st.markdown(render_checklist_tt(a["tt_checks"]), unsafe_allow_html=True)

                if a["vcp_detectado"]:
                    contr_str = " → ".join([f"{x:.0f}%" for x in a["vcp_contracciones"]])
                    st.markdown(f"""<div style='margin-top:12px;background:#0A1E3D;
                        border:1px solid #1E3A6E;border-radius:6px;padding:10px 12px;
                        font-family:JetBrains Mono,monospace;font-size:11px'>
                        <div style='color:#1E6FD9;font-size:9px;text-transform:uppercase;
                        letter-spacing:.1em;margin-bottom:6px'>VCP</div>
                        <div style='color:#8895B0'>Contracciones: <b style='color:#F0F4FF'>{contr_str}</b></div>
                        <div style='color:#8895B0'>Pivot: <b style='color:#00C896'>${a['vcp_pivot']:,.2f}</b></div>
                        <div style='color:#8895B0'>Tight: <b style='color:#F0F4FF'>{a['vcp_tight']:.1f}%</b></div>
                        <div style='color:#8895B0'>Vol seco: <b style='color:#F0F4FF'>{'Sí'if a['vcp_vol_seco']else'No'}</b></div>
                        </div>""", unsafe_allow_html=True)

                if a["pp_detectado"]:
                    st.markdown(f"""<div style='margin-top:8px;background:#0A2D1E;
                        border:1px solid #0F5038;border-radius:6px;padding:10px 12px;
                        font-family:JetBrains Mono,monospace;font-size:11px'>
                        <div style='color:#00C896;font-size:9px;text-transform:uppercase;
                        letter-spacing:.1em;margin-bottom:6px'>POCKET PIVOT</div>
                        <div style='color:#8895B0'>Hace: <b style='color:#F0F4FF'>{a['pp_dias_atras']} rueda(s)</b></div>
                        <div style='color:#8895B0'>Vol relativo: <b style='color:#00C896'>{a['pp_vol_rel']:.1f}×</b></div>
                        <div style='color:#8895B0'>Cerca de MM: <b style='color:#F0F4FF'>{'Sí'if a['pp_cerca_mm']else'No'}</b></div>
                        </div>""", unsafe_allow_html=True)

                # Stop sugerido
                if a["vcp_pivot"]:
                    stop_pct = 7 if a["tipo"] == "acc" else 8
                    stop_precio = round(a["precio"] * (1 - stop_pct/100), 2)
                    st.markdown(f"""<div style='margin-top:8px;background:#1A0D0D;
                        border:1px solid #3D1515;border-radius:6px;padding:8px 12px;
                        font-family:JetBrains Mono,monospace;font-size:11px'>
                        <div style='color:#FF4757;font-size:9px;text-transform:uppercase;
                        letter-spacing:.1em;margin-bottom:4px'>STOP SUGERIDO</div>
                        <div style='color:#FF4757'>${stop_precio:,.2f} (−{stop_pct}%)</div>
                        </div>""", unsafe_allow_html=True)


# ── TAB 1: VCP ──
with tab1:
    st.markdown("<p style='font-family:JetBrains Mono,monospace;font-size:11px;color:#2A3550'>"
                "Activos en Stage 2 con contracciones de volatilidad progresivas — "
                "buscando el breakout del pivot.</p>", unsafe_allow_html=True)
    render_tab_activos(vcp_list, "Sin VCPs detectados. Bajá el TT mínimo o desactivá el filtro de Stage 2.")

# ── TAB 2: POCKET PIVOT ──
with tab2:
    st.markdown("<p style='font-family:JetBrains Mono,monospace;font-size:11px;color:#2A3550'>"
                "Días alcistas con volumen superior al mayor volumen bajista de los últimos 10 días — "
                "entrada de bajo riesgo antes del breakout.</p>", unsafe_allow_html=True)
    render_tab_activos(pp_list, "Sin Pocket Pivots detectados.")

# ── TAB 3: AMBOS ──
with tab3:
    st.markdown("<p style='font-family:JetBrains Mono,monospace;font-size:11px;color:#2A3550'>"
                "Setups de máxima convicción — VCP formado Y Pocket Pivot confirmado. "
                "Son los candidatos más fuertes del día.</p>", unsafe_allow_html=True)
    render_tab_activos(both_list, "Sin setups con VCP + PP simultáneos hoy.")

# ── TAB 4: OBSERVACIÓN ──
with tab4:
    st.markdown("<p style='font-family:JetBrains Mono,monospace;font-size:11px;color:#2A3550'>"
                "TT score ≥ 4, Stage 2 sólido, pero sin señal de entrada hoy. "
                "Monitorear próximas ruedas.</p>", unsafe_allow_html=True)
    render_tab_activos(obs_list, "Sin activos en observación.")

# ── TAB 5: FICHA ──
with tab5:
    st.markdown("<p style='font-family:JetBrains Mono,monospace;font-size:11px;color:#2A3550'>"
                "Análisis completo de Trend Template + VCP + Pocket Pivot para cualquier ticker.</p>",
                unsafe_allow_html=True)

    fc1, fc2 = st.columns([1, 3])
    with fc1:
        t_input  = st.text_input("Ticker", value="GGAL", key="t_ficha")
        tipo_sel = st.selectbox("Tipo", ["Acción local","CEDEAR"], key="tipo_ficha")
        btn_f    = st.button("ANALIZAR", key="btn_f")

    if btn_f and t_input:
        tk = t_input.strip().upper()
        tp = "ced" if tipo_sel == "CEDEAR" else "acc"
        existente = next((r for r in res if r["ticker"] == tk), None)
        if existente:
            a = existente
        else:
            with st.spinner(f"Descargando {tk}..."):
                a = analizar_minervini(tk, tp)

        if a:
            with fc2:
                sc = señal_badge(a["señal"])
                st.markdown(
                    f"<div style='font-family:JetBrains Mono,monospace'>"
                    f"<span style='font-size:24px;font-weight:700;color:#F0F4FF'>{a['ticker']}</span>"
                    f"<span style='font-size:12px;color:#3A4560;margin-left:10px'>"
                    f"{'CEDEAR'if a['tipo']=='ced'else'Acción local'}</span>"
                    f"<span style='margin-left:12px'>{sc}</span>"
                    f"<span style='margin-left:12px;font-size:12px;color:#3A4560'>"
                    f"Score {a['score_total']}/100</span></div>",
                    unsafe_allow_html=True
                )

            m1,m2,m3,m4,m5,m6 = st.columns(6)
            for col, lbl, val in [
                (m1,"Precio",       f"${a['precio']:,.2f}"),
                (m2,"Var día",      f"{'+'if a['var_dia']>=0 else ''}{a['var_dia']:.2f}%"),
                (m3,"TT Score",     f"{a['tt_score']}/6"),
                (m4,"Stage 2",      "✓ Sí" if a["stage2"] else "✗ No"),
                (m5,"Desde máx.",   f"−{a['pct_from_high']:.1f}%"),
                (m6,"Pivot VCP",    f"${a['vcp_pivot']:,.2f}" if a["vcp_pivot"] else "—"),
            ]:
                with col: st.metric(lbl, val)

            col_c, col_d = st.columns([2,1])
            with col_c:
                fig = mini_chart_minervini(a)
                if fig: st.plotly_chart(fig, use_container_width=True,
                                        config={"displayModeBar": False})
            with col_d:
                st.markdown(render_checklist_tt(a["tt_checks"]), unsafe_allow_html=True)
        else:
            with fc2:
                st.error(f"Sin datos para {tk}. Verificá el nombre.")
