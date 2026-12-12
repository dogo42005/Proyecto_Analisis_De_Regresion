"""Modelos competidores del póster (Hito 3, Rol 1): no linealidad del LTV e interacciones.

Uso:  python src/modelos_competidores.py
      (o importar las funciones desde notebooks/rol1_modelos_competidores.ipynb)

Responde a las observaciones 2 y 3 del profesor sobre el avance: el LTV no es monótono y el
modelo lo trata como lineal. Se comparan, siempre sobre el reducido lineal del Hito 2 (M0):
  M1  + LTV²                                (término cuadrático)
  M2  + tramo80 = max(LTV − 80, 0)          (lineal por tramos, quiebre donde cambia el seguro)
  M3  + tramo80 + tramo80 × con_seguro      (pendiente sobre 80 distinta con y sin seguro)
  M4  + tramo80 + tramo80 × mi_pct          (pendiente sobre 80 según el % de cobertura)
  M5  + ocupación × LTV                     (efecto del LTV distinto según ocupación)
  M6  + LTV² + ocupación × LTV              (ambas cosas)
Además se agrega el modelo final del póster (M1 sin la indicadora con_seguro; decisiones M y N).
Como no contiene a M0 (le falta con_seguro), no se compara con F contra M0 sino contra M1.
No se usa la fecha de liquidación como predictor (no se conoce al originar; observación 4).
Ajuste solo con entrenamiento; validación contra la lgd original.

Salidas:
  outputs/tables/comp_01_comparacion.csv   p, R² aj., AIC, BIC, F vs. M0, RMSE y MAE de validación
  outputs/tables/comp_02_coef_ltv.csv      coeficientes de los términos con LTV en cada modelo
  outputs/tables/comp_03_conteos.csv       créditos por tramo de LTV, seguro y ocupación (entrenamiento)
  outputs/figures/comp_efecto_ltv.(png|pdf) efecto parcial del LTV en M0, M1 y M2
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelos as M  # reutiliza la carga de datos y los bloques del Hito 2

ROOT = M.ROOT
TAB_DIR, FIG_DIR = M.TAB_DIR, M.FIG_DIR
QUIEBRE = 80  # LTV desde el que se exige seguro hipotecario

# Base: reducido lineal del Hito 2 (decisión L)
BLOQUES_RED = [b for b in M.BLOQUES if b not in M.FUERA_REDUCIDO]
OCUP = "C(occupancy_status, Treatment('P'))"


def cargar():
    """Base de modelamiento con la variable de tramo agregada"""
    df = M.cargar()
    df["tramo80"] = np.maximum(df["ltv"] - QUIEBRE, 0)  # 0 hasta 80, crece 1 por punto después
    return df


def formulas():
    """Fórmulas de los modelos competidores (todas contienen a M0)"""
    base = M.formula(BLOQUES_RED)
    return {
        "M0 reducido lineal": base,
        "M1 + LTV²": base + " + I(ltv**2)",
        "M2 + tramo LTV>80": base + " + tramo80",
        "M3 + tramo × con seguro": base + " + tramo80 + tramo80:con_seguro",
        "M4 + tramo × % seguro": base + " + tramo80 + tramo80:mi_pct",
        "M5 + ocupación × LTV": base + f" + ltv:{OCUP}",
        "M6 + LTV² + ocupación × LTV": base + f" + I(ltv**2) + ltv:{OCUP}",
        FINAL: M.formula(M.MODELO_FINAL),  # M1 sin con_seguro (decisión N)
    }


FINAL = "Final: M1 sin indicadora de seguro"


def ajustar(df, forms=None):
    """Ajusta cada fórmula con entrenamiento"""
    train = df[df["split"] == "train"]
    forms = forms or formulas()
    return {k: smf.ols(f, data=train).fit() for k, f in forms.items()}


def anidado(chico, grande):
    """True si todos los términos de 'chico' están en 'grande' (requisito de la prueba F)"""
    return set(chico.model.exog_names) <= set(grande.model.exog_names)


def comparacion(df, fits):
    """Tabla de comparación: tamaño, ajuste, F anidada contra M0 y error de validación.
    El modelo final no contiene a M0 (le falta con_seguro): su F se calcula contra M1, que sí lo
    contiene, y se indica en la columna 'F_contra'."""
    valid = df[df["split"] == "valid"]
    m0, m1 = fits["M0 reducido lineal"], fits["M1 + LTV²"]
    filas = []
    for k, m in fits.items():
        e = valid["lgd"] - m.predict(valid)
        if m is m0:
            F, p, contra = np.nan, np.nan, ""
        elif anidado(m0, m):
            F, p, _ = m.compare_f_test(m0)
            contra = "M0"
        else:  # final: se compara con M1 (sacar con_seguro de M1)
            F, p, _ = m1.compare_f_test(m)
            contra = "M1"
        filas.append({"modelo": k, "parametros": int(m.df_model + 1), "r2_ajustado": m.rsquared_adj,
                      "aic": m.aic, "bic": m.bic, "F_vs_M0": F, "p_vs_M0": p, "F_contra": contra,
                      "rmse_valid": np.sqrt((e ** 2).mean()), "mae_valid": e.abs().mean()})
    tab = pd.DataFrame(filas)
    tab["delta_aic"] = tab["aic"] - tab["aic"].min()
    tab["delta_bic"] = tab["bic"] - tab["bic"].min()
    return tab


def coef_ltv(fits):
    """Coeficientes de todos los términos que involucran al LTV"""
    filas = []
    for k, m in fits.items():
        for t in m.params.index:
            if "ltv" in t or "tramo80" in t:
                filas.append({"modelo": k, "termino": t, "coef": m.params[t], "ee": m.bse[t],
                              "p": m.pvalues[t]})
    return pd.DataFrame(filas)


def conteos(df):
    """Cuántos créditos hay en cada combinación que usan los términos nuevos (entrenamiento)"""
    t = df[df["split"] == "train"].assign(ltv_sobre_80=lambda d: d["ltv"] > QUIEBRE)
    return pd.crosstab([t["ltv_sobre_80"], t["con_seguro"]], t["occupancy_status"], margins=True)


def vertice(m):
    """LTV donde la parábola de M1 cambia de dirección: −b1 / (2·b2)"""
    return -m.params["ltv"] / (2 * m.params["I(ltv ** 2)"])


def figura_efecto(df, fits, ruta=None):
    """Efecto parcial del LTV (solo los términos con LTV, centrado en LTV = 80)"""
    x = np.linspace(df["ltv"].min(), df["ltv"].max(), 200)
    curvas = {
        "M0 lineal": lambda m: m.params["ltv"] * (x - 80),
        "M1 + LTV²": lambda m: m.params["ltv"] * (x - 80) + m.params["I(ltv ** 2)"] * (x ** 2 - 80 ** 2),
        "M2 tramos (quiebre 80)": lambda m: m.params["ltv"] * (x - 80) + m.params["tramo80"] * np.maximum(x - 80, 0),
    }
    claves = {"M0 lineal": "M0 reducido lineal", "M1 + LTV²": "M1 + LTV²",
              "M2 tramos (quiebre 80)": "M2 + tramo LTV>80"}
    estilos = {"M0 lineal": (M.INK_2, "--"), "M1 + LTV²": (M.COLORS["train"], "-"),
               "M2 tramos (quiebre 80)": (M.COLORS["valid"], "-")}
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    for nom, f in curvas.items():
        c, ls = estilos[nom]
        ax.plot(x, f(fits[claves[nom]]), color=c, linestyle=ls, linewidth=2, label=nom)
    ax.axvline(QUIEBRE, color=M.INK_2, linestyle=":", linewidth=0.8)
    ax.text(QUIEBRE, ax.get_ylim()[1], " se exige seguro", va="top", fontsize=8, color=M.INK_2)
    ax.set_xlabel("LTV (%)")
    ax.set_ylabel("Cambio en la LGD respecto de LTV = 80")
    ax.set_title("Efecto parcial del LTV (resto de variables constantes)", loc="left")
    ax.legend(frameon=False, fontsize=8)
    M.coma_ejes(ax)
    fig.tight_layout()
    if ruta:
        for ext in ("png", "pdf"):
            fig.savefig(f"{ruta}.{ext}", dpi=150)
    plt.close(fig)  # se cierra para que el notebook la muestre una sola vez con display()
    return fig


def figura_efecto_final(df, m, ruta=None):
    """Efecto parcial del LTV en el modelo final (M1) con IC 95 %, centrado en LTV = 80"""
    x = np.linspace(df["ltv"].min(), df["ltv"].max(), 200)
    b = m.params[["ltv", "I(ltv ** 2)"]].values
    V = m.cov_params().loc[["ltv", "I(ltv ** 2)"], ["ltv", "I(ltv ** 2)"]].values
    X = np.column_stack([x - QUIEBRE, x ** 2 - QUIEBRE ** 2])  # diferencias respecto de LTV = 80
    efecto = X @ b
    ee = np.sqrt(np.einsum("ij,jk,ik->i", X, V, X))  # error estándar de cada punto de la curva
    vert = -b[0] / (2 * b[1])
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    ax.fill_between(x, efecto - 1.96 * ee, efecto + 1.96 * ee, color=M.COLORS["train"], alpha=0.2,
                    linewidth=0, label="IC 95 %")
    ax.plot(x, efecto, color=M.COLORS["train"], linewidth=2.2, label="Modelo final (LTV + LTV²)")
    ax.axhline(0, color=M.INK_2, linewidth=0.6)
    ax.axvline(QUIEBRE, color=M.INK_2, linestyle=":", linewidth=0.8)
    ax.text(QUIEBRE, ax.get_ylim()[0], "se exige seguro desde LTV 80 % ", va="bottom", ha="right", fontsize=8, color=M.INK_2)
    if x.min() <= vert <= x.max():
        ax.axvline(vert, color=M.INK_2, linestyle="--", linewidth=0.6)
    ax.set_xlabel("LTV (%)")
    ax.set_ylabel("Cambio en la LGD respecto de LTV = 80")
    ax.set_title("Efecto parcial del LTV en el modelo final (resto constante)", loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    M.coma_ejes(ax)
    fig.tight_layout()
    if ruta:
        for ext in ("png", "pdf"):
            fig.savefig(f"{ruta}.{ext}", dpi=200)
    plt.close(fig)
    return fig, vert


def main():
    df = cargar()
    fits = ajustar(df)
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    tab = comparacion(df, fits)
    tab.round(4).to_csv(TAB_DIR / "comp_01_comparacion.csv", index=False)
    coef_ltv(fits).round(6).to_csv(TAB_DIR / "comp_02_coef_ltv.csv", index=False)
    conteos(df).to_csv(TAB_DIR / "comp_03_conteos.csv")
    figura_efecto(df, fits, FIG_DIR / "comp_efecto_ltv")
    figura_efecto_final(df, fits[FINAL], FIG_DIR / "final_efecto_ltv")  # figura del póster (modelo final)
    print(tab.round(4).to_string(index=False))
    print(f"\nVértice de la parábola: M1 LTV = {vertice(fits['M1 + LTV²']):.1f} · "
          f"final LTV = {vertice(fits[FINAL]):.1f}")


if __name__ == "__main__":
    main()
