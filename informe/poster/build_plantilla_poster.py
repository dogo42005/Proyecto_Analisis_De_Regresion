"""Plantilla base A0 del póster (maqueta v2, paleta verde/teal por bloques).
Uso: python build_plantilla_poster.py <carpeta_repo> <salida.pdf>"""
import sys
from pathlib import Path
import pandas as pd
from PIL import Image
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle, Spacer, Image as RLImage
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

REPO = Path(sys.argv[1])
OUT = sys.argv[2]
FIG = REPO / "outputs" / "figures"
TAB = REPO / "outputs" / "tables"

D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("S", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SB", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("SI", D + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("SBI", D + "DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFontFamily("S", normal="S", bold="SB", italic="SI", boldItalic="SBI")

# paleta azul navy (apta para impresión)
OSC = colors.HexColor("#1B2F4E")     # azul navy: títulos y barras
VERDE = colors.HexColor("#2F5D8A")
TEAL = colors.HexColor("#2F5D8A")
MENTA = colors.HexColor("#2F5D8A")
SUAVE = colors.HexColor("#EEF3F9")
MENTA2 = colors.HexColor("#FBE7C2")
GRISF = colors.HexColor("#F5F7FA")
BLANCO = colors.white
PH = colors.HexColor("#FFF3D1")      # recuadro de texto pendiente
PHB = colors.HexColor("#C98A1B")

W, H = 841 * mm, 1189 * mm
M = 20 * mm
G = 9 * mm                            # separación entre bloques
PAD = 8 * mm


def estilos(color_txt):
    b = ParagraphStyle("b", fontName="S", fontSize=24, leading=32, textColor=color_txt, spaceAfter=8)
    return {
        "body": b,
        "bul": ParagraphStyle("bu", parent=b, leftIndent=24, bulletIndent=2, spaceAfter=5),
        "cap": ParagraphStyle("c", fontName="SI", fontSize=19, leading=24, textColor=color_txt, spaceAfter=10),
        "q": ParagraphStyle("q", parent=b, fontName="SB", fontSize=27, leading=36),
    }


OSCURO_TXT = estilos(colors.HexColor("#1A1A1A"))
CLARO_TXT = estilos(colors.HexColor("#1A1A1A"))
ph_st = ParagraphStyle("ph", fontName="SI", fontSize=22, leading=29, textColor=colors.HexColor("#6B4A0E"))
celda = ParagraphStyle("t", fontName="S", fontSize=20, leading=25)
celdab = ParagraphStyle("tb", fontName="SB", fontSize=20, leading=25, textColor=BLANCO)


def placeholder(texto, ancho, alto=None):
    t = Table([[Paragraph(texto, ph_st)]], colWidths=[ancho], rowHeights=[alto] if alto else None)
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 2.5, PHB), ("BACKGROUND", (0, 0), (-1, -1), PH),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                           ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    return [t, Spacer(1, 10)]


def fig(nombre, ancho, alto_max=None):
    w, h = Image.open(FIG / nombre).size
    a, al = ancho, ancho * h / w
    if alto_max and al > alto_max:
        a, al = alto_max * w / h, alto_max
    return RLImage(str(FIG / nombre), width=a, height=al)


def tabla(filas, anchos, total, resaltar=None):
    data = [[Paragraph(str(c), celdab if i == 0 else celda) for c in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=[a * total for a in anchos])
    est = [("BACKGROUND", (0, 0), (-1, 0), OSC), ("BACKGROUND", (0, 1), (-1, -1), BLANCO),
           ("LINEBELOW", (0, 0), (-1, -1), 0.8, colors.HexColor("#C3CFDD")),
           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 4),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    for i in range(2, len(filas), 2):
        est.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#EEF3F9")))
    if resaltar:
        est.append(("BACKGROUND", (0, resaltar), (-1, resaltar), MENTA2))
    t.setStyle(TableStyle(est))
    return [t, Spacer(1, 10)]


def coma(x, d):
    return f"{x:.{d}f}".replace(".", ",")


def alto(flow, ancho):
    h = 0
    for f in flow:
        h += f.wrap(ancho, H)[1] + (f.getSpaceAfter() if hasattr(f, "getSpaceAfter") else 0)
    return h


def poner(c, flow, x, ytop, ancho):
    y = ytop
    for f in flow:
        fh = f.wrap(ancho, H)[1]
        y -= fh
        # centra imágenes
        dx = (ancho - f.drawWidth) / 2 if isinstance(f, RLImage) else 0
        f.drawOn(c, x + dx, y)
        y -= f.getSpaceAfter() if hasattr(f, "getSpaceAfter") else 0
    return y


AVISOS = []


def bloque(c, x, ytop, w, h, fondo, num, titulo, flow, claro_txt, rol=None):
    """Bloque blanco con borde y barra de título del color 'fondo'; avisa si no cabe."""
    c.setFillColor(BLANCO)
    c.setStrokeColor(fondo)
    c.setLineWidth(3)
    c.rect(x, ytop - h, w, h, fill=1, stroke=1)
    y = ytop
    if titulo:
        TB = 20 * mm
        c.setFillColor(fondo)
        c.rect(x, ytop - TB, w, TB, fill=1, stroke=0)
        c.setFillColor(BLANCO)
        tam = 34
        while pdfmetrics.stringWidth(titulo, "SB", tam) > w - 2 * PAD - 34 * mm and tam > 22:
            tam -= 1
        if num:
            c.setFont("SB", 38)
            c.drawString(x + PAD, ytop - TB / 2 - 13, num)
        c.setFont("SB", tam)
        c.drawString(x + PAD + (16 * mm if num else 0), ytop - TB / 2 - 11, titulo)
        if rol:
            c.setFont("SI", 17)
            c.drawRightString(x + w - PAD, ytop - TB / 2 - 6, rol)
        y -= TB
    y -= PAD
    usado = ytop - y + alto(flow, w - 2 * PAD) + PAD
    if usado > h:
        AVISOS.append(f"'{titulo or num}' se pasa {(usado - h) / mm:.0f} mm")
    else:
        AVISOS.append(f"'{titulo or num}' libre {(h - usado) / mm:.0f} mm")
    poner(c, flow, x + PAD, y, w - 2 * PAD)


def banda_lateral(c, x, ytop, h, texto, fondo=OSC):
    """Franja vertical con el nombre de la sección (como 'Methods + Results')."""
    c.setFillColor(fondo)
    c.rect(x, ytop - h, 22 * mm, h, fill=1, stroke=0)
    c.saveState()
    c.translate(x + 15 * mm, ytop - h / 2)
    c.rotate(90)
    c.setFillColor(BLANCO)
    c.setFont("SB", 34)
    c.drawCentredString(0, 0, texto)
    c.restoreState()


# ---------- datos ----------
comp = pd.read_csv(TAB / "comp_01_comparacion.csv")
coef = pd.read_csv(TAB / "final_02_coeficientes.csv", index_col=0)
err = pd.read_csv(TAB / "final_08_errores.csv", index_col=0)

filas_comp = [["Modelo (sobre M0)", "p", "AIC", "BIC", "F vs M0 (p)", "RMSE val."]]
for _, r in comp.iterrows():
    fp = "—" if pd.isna(r.F_vs_M0) else f"{coma(r.F_vs_M0, 2)} ({coma(r.p_vs_M0, 4)})"
    if r.get("F_contra", "") == "M1":  # el modelo final no contiene a M0: su F es contra M1
        fp += " vs M1"
    filas_comp.append([r.modelo, int(r.parametros), coma(r.aic, 1), coma(r.bic, 1), fp, coma(r.rmse_valid, 4)])

claves = [("np.log(orig_upb)", "log(monto)"), ("ltv", "LTV"), ("I(ltv ** 2)", "LTV²"),
          ("mi_pct", "% cobertura"),  # decisión N: el modelo final ya no tiene con_seguro
          ("orig_interest_rate", "Tasa"), ("credit_score", "Puntaje")]
filas_coef = [["Término", "β̂", "IC 95 %", "p"]]
for k, nom in claves:
    r = coef.loc[k]
    d = 5 if abs(r.estimacion) < 0.01 else 4
    lo, hi = r.estimacion - 1.96 * r.ee, r.estimacion + 1.96 * r.ee
    p = "&lt;0,001" if r.p < 0.001 else coma(r.p, 3)
    filas_coef.append([nom, coma(r.estimacion, d), f"[{coma(lo, d)}; {coma(hi, d)}]", p])

filas_err = [["Conjunto", "n", "RMSE", "MAE", "R²"]]
for k, nom in [("entrenamiento", "Entren."), ("validacion", "Validación"), ("nulo_en_validacion", "Nulo (val.)")]:
    r = err.loc[k]
    filas_err.append([nom, f"{int(r.n):,}".replace(",", "."), coma(r.rmse, 4), coma(r.mae, 4),
                      "—" if pd.isna(r.r2_fuera_de_muestra) else coma(r.r2_fuera_de_muestra, 3)])

# ---------- lienzo (v3: más espacio a modelo final y validación) ----------
c = canvas.Canvas(OUT, pagesize=(W, H))
c.setTitle("Plantilla base póster LGD (v5, azul navy)")
c.setFillColor(BLANCO)
c.rect(0, 0, W, H, fill=1, stroke=0)
IW = W - 2 * M

# encabezado
c.setFillColor(OSC)
c.setFont("SB", 66)
c.drawCentredString(W / 2, H - 45 * mm, "¿QUÉ EXPLICA LA PÉRDIDA EN HIPOTECAS")
c.drawCentredString(W / 2, H - 72 * mm, "QUE CAEN EN INCUMPLIMIENTO?")
c.setFont("S", 32)
c.setFillColor(VERDE)
c.drawCentredString(W / 2, H - 90 * mm, "Regresión lineal de la LGD en créditos Freddie Mac originados en 2007  [título provisorio]")
c.setStrokeColor(OSC)
c.setLineWidth(3)
c.line(M, H - 97 * mm, W - M, H - 97 * mm)
c.line(M, H - 112 * mm, W - M, H - 112 * mm)
c.setFillColor(OSC)
c.setFont("SB", 25)
c.drawString(M + 4 * mm, H - 107 * mm, "Diego Olivares · Amelie Ramírez · Enzo Balboni · Joaquín Ortuzar")
c.setFont("S", 25)
c.drawRightString(W - M - 4 * mm, H - 107 * mm, "EYP2307 Análisis de Regresión · Prof. Ricardo Olea · PUC Chile")
y = H - 120 * mm


def figura_suelta(c, nombre, x, ytop, w, h, pie):
    """Panel gris con una figura centrada y su pie."""
    c.setFillColor(GRISF)
    c.rect(x, ytop - h, w, h, fill=1, stroke=0)
    cp = Paragraph(pie, OSCURO_TXT["cap"])
    cp.wrap(w - 10 * mm, H)
    im = fig(nombre, w - 10 * mm, alto_max=h - 14 * mm - cp.height)
    im.wrap(0, 0)
    im.drawOn(c, x + (w - im.drawWidth) / 2, ytop - 5 * mm - im.drawHeight)
    cp.drawOn(c, x + 5 * mm, ytop - 7 * mm - im.drawHeight - cp.height)


# ---- fila A: motivación | LGD | datos ----
hA = 142 * mm
w3 = (IW - 2 * G) / 3
bloque(c, M, y, w3, hA, TEAL, "1", "Motivación y pregunta",
       placeholder("[Rol 4: 1–2 líneas con tus palabras: por qué importa la LGD.]", w3 - 2 * PAD) +
       [Paragraph("¿Qué características de originación del crédito y de la propiedad explican la pérdida dado el "
                  "incumplimiento (LGD) en hipotecas de tasa fija originadas en 2007 y adquiridas por Freddie Mac?",
                  ParagraphStyle("q2", parent=CLARO_TXT["q"], fontSize=25, leading=33))], True, "Rol 4")
figura_suelta(c, "poster/poster_eda_1_distribucion_lgd.png", M + w3 + G, y, w3, hA,
              "Distribución de la LGD (respuesta). [pie de Rol 4]")
bloque(c, M + 2 * (w3 + G), y, w3, hA, MENTA, "2", "Datos",
       [Paragraph(t, OSCURO_TXT["bul"], bulletText="•") for t in [
           "<b>Fuente:</b> Freddie Mac, <i>Single-Family Loan-Level Dataset</i>, originaciones 2007.",
           "<b>LGD</b> = pérdida / saldo al liquidar.",
           "<b>4.043 → 3.956</b> créditos tras la limpieza; solo predictores <b>conocidos al originar</b>.",
           "<b>Partición temporal 80/20:</b> entrenamiento 3.153 (2008–14) · validación 803 (2015–25)."]],
       False, "Rol 4")
y -= hA + G

# ---- fila B: EDA y transformaciones (más compacta) ----
hB = 175 * mm
banda_lateral(c, M, y, hB, "3  EDA y transf.")
xb = M + 22 * mm
wr = 250 * mm
wl = IW - 22 * mm - wr - G
wf = (wl - G) / 2
figura_suelta(c, "poster/poster_eda_3_factores.png", xb, y, wf, hB,
              "LGD por ocupación, propósito y unidades. [pie de Rol 4]")
figura_suelta(c, "poster/poster_eda_2_monto_log.png", xb + wf + G, y, wf, hB,
              "LGD vs. monto: escala original y log. [pie de Rol 4]")
xr = xb + wl + G
items = [
    ("Monto → log(monto)", "Relación más recta y coeficiente interpretable."),
    ("Seguro → % de cobertura", "Vale 0 en 2/3 de los créditos: no admite log."),
    ("LTV no monótono", "Sube hasta 70–80 % y luego baja: se aborda en los modelos."),
    ("Resto en escala original", "Transformarlos no cambia su relación con la LGD."),
]
tonos = [OSC, VERDE, TEAL, VERDE]
hi = (hB - 3 * 4 * mm) / 4
yy = y
st = ParagraphStyle("it", fontName="S", fontSize=21, leading=27, textColor=colors.HexColor("#1A1A1A"))
for i, ((tit, txt), col) in enumerate(zip(items, tonos)):
    c.setFillColor(SUAVE)
    c.rect(xr, yy - hi, wr, hi, fill=1, stroke=0)
    c.setFillColor(col)
    c.rect(xr, yy - hi, 3 * mm, hi, fill=1, stroke=0)
    c.circle(xr + 15 * mm, yy - hi / 2, 9 * mm, fill=1, stroke=0)
    c.setFillColor(BLANCO)
    c.setFont("SB", 30)
    c.drawCentredString(xr + 15 * mm, yy - hi / 2 - 10, str(i + 1))
    para = Paragraph(f"<b>{tit}</b><br/>{txt}", st)
    para.wrap(wr - 34 * mm, hi)
    para.drawOn(c, xr + 28 * mm, yy - hi / 2 - para.height / 2)
    yy -= hi + 4 * mm
y -= hB + G

# ---- fila C: modelos competidores y selección ----
hC = 172 * mm
banda_lateral(c, M, y, hC, "4  Modelos (Rol 1)", VERDE)
xc = M + 22 * mm
wr = 250 * mm
wl = IW - 22 * mm - wr - G
c.setFillColor(GRISF)
c.rect(xc, y - hC, wl, hC, fill=1, stroke=0)
c.setFillColor(OSC)
c.setFont("SB", 28)
c.drawCentredString(xc + wl / 2, y - 12 * mm, "Competidores sobre el reducido lineal del avance (M0)")
nodos = [("M0", "reducido\nlineal"), ("M1", "+ LTV²"), ("M2", "+ tramo\n>80"), ("M3", "tramo ×\nseguro"),
         ("M4", "tramo ×\n% seguro"), ("M5", "ocup. ×\nLTV"), ("M6", "LTV² +\nocup.×LTV")]
yc = y - 46 * mm
paso = (wl - 50 * mm) / 6
c.setStrokeColor(OSC)
c.setLineWidth(3)
c.line(xc + 25 * mm, yc, xc + 25 * mm + 6 * paso, yc)
for i, (n, lab) in enumerate(nodos):
    cx = xc + 25 * mm + i * paso
    col = OSC if n == "M1" else (VERDE if n == "M0" else TEAL)
    c.setFillColor(BLANCO)
    c.circle(cx, yc, 12 * mm, fill=1, stroke=0)
    c.setFillColor(col)
    c.circle(cx, yc, 10 * mm, fill=1, stroke=0)
    c.setFillColor(BLANCO)
    c.setFont("SB", 28)
    c.drawCentredString(cx, yc - 10, n)
    c.setFillColor(OSC)
    c.setFont("SB" if n == "M1" else "S", 18)
    lines = lab.split("\n")
    base = yc - 18 * mm if i % 2 == 0 else yc + 16 * mm + (len(lines) - 1) * 7 * mm
    for k, linea in enumerate(lines):
        c.drawCentredString(cx, base - k * 7 * mm, linea)
t = tabla(filas_comp, [0.36, 0.06, 0.11, 0.11, 0.21, 0.15], wl - 12 * mm, resaltar=2)[0]
t.wrap(wl - 12 * mm, H)
t.drawOn(c, xc + 6 * mm, y - hC + 6 * mm)
bloque(c, xc + wl + G, y, wr, hC, MENTA, "", "Selección",
       placeholder("[Rol 1: 3–4 viñetas con tus palabras: criterios (F, AIC/BIC, validación) y por qué se elige "
                   "el modelo final. Base: notebook rol1 y decisión M.]", wr - 2 * PAD), False, "Rol 1")
y -= hC + G

# ---- fila D: MODELO FINAL (protagonista, ancho completo) ----
hD = 238 * mm
c.setFillColor(BLANCO)
c.setStrokeColor(OSC)
c.setLineWidth(5)
c.rect(M, y - hD, IW, hD, fill=1, stroke=1)
TBF = 24 * mm
c.setFillColor(OSC)
c.rect(M, y - TBF, IW, TBF, fill=1, stroke=0)
c.setFillColor(BLANCO)
c.setFont("SB", 44)
c.drawString(M + PAD, y - TBF / 2 - 15, "5")
c.drawString(M + PAD + 18 * mm, y - TBF / 2 - 15, "Modelo final")
c.setFont("SI", 17)
c.drawRightString(W - M - PAD, y - TBF / 2 - 6, "Rol 1")
ytop_in = y - TBF - PAD
w1 = 290 * mm   # ecuación y tabla
w2 = 275 * mm   # figura del efecto del LTV
w3d = IW - w1 - w2 - 2 * PAD - 2 * G
x1 = M + PAD
eq = Paragraph("LGD = β₀ + β₁ log(monto) + β₂ LTV + β₃ LTV² + β₄ %seguro + β₅ tasa + "
               "β₆ puntaje + factores + ε", ParagraphStyle("eq", parent=CLARO_TXT["body"], fontSize=21, leading=28))
flow = [eq] + tabla(filas_coef, [0.27, 0.19, 0.38, 0.16], w1) + [
    Paragraph("Factores: propósito, ocupación, división, unidades, n.º deudores, tipo de propiedad y canal. "
              "Pendiente: confirmar el modelo el jueves 10.", CLARO_TXT["cap"])]
poner(c, flow, x1, ytop_in, w1)
AVISOS.append(f"modelo final col1 usa {(alto(flow, w1)) / mm:.0f} mm de {(ytop_in - (y - hD) - PAD) / mm:.0f}")
x2 = x1 + w1 + G
hpanel = ytop_in - (y - hD) - PAD
c.setFillColor(GRISF)
c.rect(x2, ytop_in - hpanel, w2, hpanel, fill=1, stroke=0)
cp = Paragraph("Efecto parcial del LTV sobre la LGD. [Rol 1: versión solo con M1 e IC 95 %; pie]", OSCURO_TXT["cap"])
cp.wrap(w2 - 10 * mm, H)
im = fig("comp_efecto_ltv.png", w2 - 10 * mm, alto_max=hpanel - 14 * mm - cp.height)
im.wrap(0, 0)
im.drawOn(c, x2 + (w2 - im.drawWidth) / 2, ytop_in - 5 * mm - im.drawHeight)
cp.drawOn(c, x2 + 5 * mm, ytop_in - 7 * mm - im.drawHeight - cp.height)
x3 = x2 + w2 + G
# recuadro destacado: hallazgo clave
hk = 95 * mm
c.setFillColor(MENTA2)
c.rect(x3, ytop_in - hk, w3d, hk, fill=1, stroke=0)
c.setFillColor(OSC)
c.setFont("SB", 26)
c.drawString(x3 + 6 * mm, ytop_in - 12 * mm, "★ Hallazgo clave")
pk = placeholder("[Grupo: 1–2 oraciones con tus palabras sobre el resultado principal (por ejemplo, qué "
                 "explica la caída de la LGD sobre LTV 80 %).]", w3d - 12 * mm)[0]
_, pkh = pk.wrap(w3d - 12 * mm, H)
pk.drawOn(c, x3 + 6 * mm, ytop_in - 18 * mm - pkh)
pi = placeholder("[Rol 1: interpretación en contexto de los coeficientes clave con tus palabras "
                 "(efecto marginal del LTV = β₂ + 2β₃·LTV).]", w3d)[0]
_, pih = pi.wrap(w3d, H)
pi.drawOn(c, x3, ytop_in - hk - 8 * mm - pih)
AVISOS.append(f"modelo final col3 usa {(hk + 8 * mm + pih) / mm:.0f} mm de {hpanel / mm:.0f}")
y -= hD + G

# ---- fila E: diagnóstico | validación ----
hF = 98 * mm
hE = y - M - hF - G
wv = (IW - G) / 2
bloque(c, M, y, wv, hE, MENTA, "6", "Diagnóstico",
       [fig("final_diagnostico.png", wv - 2 * PAD),
        Paragraph("Residuos, Q-Q, tiempo e influencia. [Rol 2: versión 2×2 para que se lea; pie]", OSCURO_TXT["cap"])] +
       placeholder("[Rol 2: 2–3 viñetas: supuestos, atípicos e influyentes, VIF, HC3.]", wv - 2 * PAD),
       False, "Rol 2")
wtab = (wv - 2 * PAD) * 0.48
bloque(c, M + wv + G, y, wv, hE, TEAL, "7", "Validación",
       tabla(filas_err, [0.32, 0.15, 0.19, 0.19, 0.15], wv - 2 * PAD, resaltar=2) +
       placeholder("[Rol 2: figura del error medio por año (final_09) o de LGD observada vs. predicha en validación]",
                   wv - 2 * PAD, 62 * mm) +
       placeholder("[Rol 2: 2 viñetas: desempeño fuera de muestra y sesgo temporal.]", wv - 2 * PAD),
       True, "Rol 2")
y -= hE + G

# ---- fila F: conclusiones | fuente e IA ----
wc = IW * 0.62
bloque(c, M, y, wc, hF, VERDE, "8", "Conclusiones",
       placeholder("[Grupo: respuesta a la pregunta, limitaciones (sesgo temporal 2008–09 y mayor dispersión "
                   "en validación) y próximos pasos.]", wc - 2 * PAD), True, "Grupo")
bloque(c, M + wc + G, y, IW - wc - G, hF, TEAL, "", "Fuente y uso de IA",
       [Paragraph("Freddie Mac, <i>Single-Family Loan-Level Dataset</i> (2007). freddiemac.com/research/datasets/"
                  "sf-loanlevel-dataset · Código: github.com/dogo42005/Proyecto_Analisis_De_Regresion",
                  ParagraphStyle("r", parent=CLARO_TXT["cap"], fontName="S", fontSize=17, leading=22))] +
       placeholder("Uso de IA: se utilizó [herramienta] para [propósito]; el análisis y las conclusiones son de "
                   "autoría del grupo. [Rol 4]", IW - wc - G - 2 * PAD), True)
c.showPage()
c.save()
print("\n".join(AVISOS))
