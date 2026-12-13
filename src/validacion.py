"""Figuras del póster para diagnóstico y validación del modelo final (Hito 3, rol de diagnóstico y validación).

Uso:  python src/validacion.py

Reutiliza la carga de datos y MODELO_FINAL de src/modelos.py (sin modificarlo) y ajusta el modelo final solo con
entrenamiento. No escribe tablas: antes de dibujar comprueba que sus cifras coincidan con las tablas ya generadas por
`python src/modelos.py --final` (final_05, final_08 y final_09) y se detiene si no coinciden.

Salidas (no sobrescriben ninguna figura existente):
  outputs/figures/final_validacion.(png|pdf)          (a) error medio por año de liquidación, ambos tramos;
                                                      (b) LGD observada vs. predicha en validación
  outputs/figures/final_diagnostico_poster.(png|pdf)  los 4 paneles de final_diagnostico en 2×2, a tamaño de póster

Las figuras se dibujan a su tamaño real de impresión (milímetros, constantes de abajo) y a 300 ppp, para que la letra
se lea en el A0 sin reescalar. Para cambiar el tamaño, editar solo esas constantes.
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.nonparametric.smoothers_lowess import lowess

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelos as M  # carga de datos, MODELO_FINAL, colores y formato con coma decimal

TAB_DIR, FIG_DIR = M.TAB_DIR, M.FIG_DIR
MM = 1 / 25.4  # milímetros -> pulgadas (matplotlib trabaja en pulgadas)
DPI = 300

# Tamaño de impresión. Bloques 6 y 7 de la plantilla: 396 mm de ancho cada uno (≈ 380 útiles) y 179 mm de alto,
# que se reparten entre figura, pie y viñetas.
TAM_VALIDACION = (380, 75)   # ancho, alto en mm: dos paneles lado a lado
TAM_DIAGNOSTICO = (230, 140)  # 2×2 más angosta, para dejar las viñetas al costado
LETRA = 13                   # puntos tipográficos a tamaño real

TOLERANCIA = 6e-5  # las tablas están redondeadas a 4 decimales


def ajustar(df):
    """Modelo final ajustado con entrenamiento, residuos e influencia (igual que M.diagnosticar)"""
    train, valid = df[df["split"] == "train"].copy(), df[df["split"] == "valid"].copy()
    m = smf.ols(M.formula(M.MODELO_FINAL), data=train).fit()
    inf = m.get_influence()
    train["h"] = inf.hat_matrix_diag
    train["r_est"] = inf.resid_studentized_external
    train["cook"] = inf.cooks_distance[0]
    q1, q3 = train["lgd"].quantile([0.25, 0.75])  # LGD atípica: regla del boxplot (decisión G)
    train["atipico_lgd"] = (train["lgd"] < q1 - 1.5 * (q3 - q1)) | (train["lgd"] > q3 + 1.5 * (q3 - q1))
    # Error = observado − predicho (positivo = el modelo subestima la LGD)
    train["error"] = train["lgd"] - m.fittedvalues
    valid["pred"] = m.predict(valid)
    valid["error"] = valid["lgd"] - valid["pred"]
    return m, train, valid


def error_por_anio(train, valid):
    """n, error medio y RMSE por año de liquidación en cada tramo (mismo cálculo que final_09)"""
    partes = []
    for tramo, d in [("entrenamiento", train), ("validacion", valid)]:
        t = (d.assign(anio=d["fecha_liq"].dt.year).groupby("anio")["error"]
             .agg(n="size", error_medio="mean", rmse=lambda x: np.sqrt((x ** 2).mean())).reset_index())
        t.insert(0, "tramo", tramo)
        partes.append(t)
    return pd.concat(partes, ignore_index=True)


def comprobar(m, train, valid, por_anio):
    """Se detiene si las cifras no coinciden con las tablas del modelo final ya versionadas"""
    problemas = []

    def igual(nombre, calculado, tabla):
        if abs(calculado - tabla) > TOLERANCIA:
            problemas.append(f"{nombre}: calculado {calculado:.5f} vs. tabla {tabla:.5f}")

    f8 = pd.read_csv(TAB_DIR / "final_08_errores.csv", index_col=0)
    e_va, e_nulo = valid["error"], valid["lgd"] - train["lgd"].mean()
    igual("RMSE validación", np.sqrt((e_va ** 2).mean()), f8.loc["validacion", "rmse"])
    igual("MAE validación", e_va.abs().mean(), f8.loc["validacion", "mae"])
    igual("error medio validación", e_va.mean(), f8.loc["validacion", "error_medio"])
    igual("RMSE entrenamiento", np.sqrt((train["error"] ** 2).mean()), f8.loc["entrenamiento", "rmse"])
    igual("RMSE modelo nulo", np.sqrt((e_nulo ** 2).mean()), f8.loc["nulo_en_validacion", "rmse"])

    f9 = pd.read_csv(TAB_DIR / "final_09_error_por_anio.csv")
    cruce = por_anio.merge(f9, on=["tramo", "anio"], suffixes=("", "_tabla"))
    if len(cruce) != len(f9) or not (cruce["n"] == cruce["n_tabla"]).all():
        problemas.append("final_09: años o n distintos")
    for col in ("error_medio", "rmse"):
        dif = (cruce[col] - cruce[f"{col}_tabla"]).abs().max()
        if dif > TOLERANCIA:
            problemas.append(f"final_09 {col}: diferencia máxima {dif:.5f}")

    f5 = pd.read_csv(TAB_DIR / "final_05_resumen_influencia.csv", index_col=0)["valor"]
    if int((train["r_est"].abs() > 3).sum()) != int(f5["n_abs_r_est_mayor_3"]):
        problemas.append("final_05: n.º de residuos con |r| > 3 distinto")
    igual("Cook máximo", train["cook"].max(), f5["cook_max"])

    if problemas:
        sys.exit("ERROR: las cifras no coinciden con las tablas del modelo final.\n  " + "\n  ".join(problemas)
                 + "\nVolver a correr `python src/modelos.py --final` antes de generar las figuras.")
    print("Comprobación OK: coincide con final_05, final_08 y final_09.")


def figura_validacion(train, valid, por_anio, ruta):
    """(a) error medio por año en ambos tramos, con el n de cada año; (b) observada vs. predicha en validación"""
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(TAM_VALIDACION[0] * MM, TAM_VALIDACION[1] * MM),
                                     gridspec_kw={"width_ratios": [1.45, 1]})

    # (a) Error medio por año. Barras: azul = entrenamiento, naranja = validación.
    colores = por_anio["tramo"].map({"entrenamiento": M.COLORS["train"], "validacion": M.COLORS["valid"]})
    ax_a.bar(por_anio["anio"], por_anio["error_medio"], color=colores, width=0.75)
    ax_a.axhline(0, color=M.INK, linewidth=0.8)
    ax_a.axvline(2014.5, color=M.INK_2, linestyle="--", linewidth=0.9)  # corte de la partición 80/20
    alto = por_anio["error_medio"].abs().max()
    for _, r in por_anio.iterrows():  # n de cada año sobre (o bajo) la barra
        y = r["error_medio"] + (0.02 if r["error_medio"] >= 0 else -0.02) * alto / 0.3
        ax_a.text(r["anio"], y, f"{int(r['n'])}", ha="center", va="bottom" if r["error_medio"] >= 0 else "top",
                  fontsize=LETRA - 3, color=M.INK_2)
    ax_a.set_ylim(-alto * 1.35, alto * 1.35)
    ax_a.set_xticks(range(2008, 2026, 2))
    ax_a.set_xlabel("Año de liquidación")
    ax_a.set_ylabel("Error medio (obs. − pred.)")
    ax_a.set_title("(a) Error medio por año (sobre cada barra: n.º de créditos)", loc="left")
    ax_a.text(2014.3, alto * 1.25, "entrenamiento ", ha="right", va="top", fontsize=LETRA - 2, color=M.COLORS["train"])
    ax_a.text(2014.7, alto * 1.25, " validación", ha="left", va="top", fontsize=LETRA - 2, color=M.COLORS["valid"])
    M.coma_ejes(ax_a, "y")

    # (b) LGD observada vs. predicha en validación (803 créditos), recta y = x y modelo nulo
    ax_b.scatter(valid["pred"], valid["lgd"], s=9, color=M.COLORS["valid"], alpha=0.45, linewidths=0, rasterized=True)
    lim = [min(valid["pred"].min(), valid["lgd"].min()) - 0.05, max(valid["pred"].max(), valid["lgd"].max()) + 0.05]
    ax_b.plot(lim, lim, color=M.INK, linewidth=1.2, label="y = x")
    ax_b.axhline(train["lgd"].mean(), color=M.INK_2, linestyle="--", linewidth=1,
                 label="Modelo nulo")  # predice siempre la LGD media de entrenamiento
    ax_b.set_xlim(valid["pred"].min() - 0.05, valid["pred"].max() + 0.05)
    ax_b.set_ylim(lim)
    e = valid["error"]
    e_nulo = valid["lgd"] - train["lgd"].mean()
    ax_b.text(0.02, 0.97, f"RMSE {M.coma(np.sqrt((e ** 2).mean()), 3)} (nulo {M.coma(np.sqrt((e_nulo ** 2).mean()), 3)})"
              f"\nMAE {M.coma(e.abs().mean(), 3)} (nulo {M.coma(e_nulo.abs().mean(), 3)})",
              transform=ax_b.transAxes, va="top", fontsize=LETRA - 2, color=M.INK)
    ax_b.set_xlabel("LGD predicha")
    ax_b.set_ylabel("LGD observada")
    ax_b.set_title(f"(b) Validación: observada vs. predicha (n = {len(valid)})", loc="left")
    # Leyenda bajo el recuadro de RMSE/MAE, en la zona sin puntos (LGD predicha baja y observada alta)
    ax_b.legend(frameon=False, fontsize=LETRA - 3, loc="upper left", bbox_to_anchor=(0, 0.80))
    M.coma_ejes(ax_b)

    fig.tight_layout(w_pad=2)
    for ext in ("png", "pdf"):
        fig.savefig(f"{ruta}.{ext}", dpi=DPI)
    plt.close(fig)


def figura_diagnostico(m, train, ruta):
    """Los mismos 4 paneles de final_diagnostico (src/modelos.py), en 2×2 y a tamaño de póster"""
    fig, axes = plt.subplots(2, 2, figsize=(TAM_DIAGNOSTICO[0] * MM, TAM_DIAGNOSTICO[1] * MM))
    ajust, res = m.fittedvalues, m.resid
    n, p = len(train), int(m.df_model + 1)
    punto = dict(s=6, color=M.COLORS["train"], alpha=0.25, linewidths=0, rasterized=True)

    ax = axes[0, 0]  # (a) residuos vs. ajustados
    ax.scatter(ajust, res, **punto)
    s = lowess(res, ajust, frac=0.3)
    ax.plot(s[:, 0], s[:, 1], color=M.INK, linewidth=2)
    ax.axhline(0, color=M.INK_2, linestyle="--", linewidth=0.8)
    ax.set_xlabel("Valores ajustados")
    ax.set_ylabel("Residuos")
    ax.set_title("(a) Residuos vs. ajustados", loc="left")
    M.coma_ejes(ax)

    ax = axes[0, 1]  # (b) QQ-plot de residuos estudentizados
    (osm, osr), (pend, inter, _) = stats.probplot(train["r_est"], dist="norm")
    ax.scatter(osm, osr, s=6, color=M.COLORS["train"], alpha=0.4, linewidths=0, rasterized=True)
    ax.plot(osm, pend * osm + inter, color=M.INK, linewidth=1.4)
    ax.set_xlabel("Cuantiles teóricos N(0, 1)")
    ax.set_ylabel("Residuos estudentizados")
    ax.set_title("(b) QQ-plot", loc="left")
    M.coma_ejes(ax)

    ax = axes[1, 0]  # (c) residuos vs. fecha de liquidación
    ax.scatter(train["fecha_liq"], res, **punto)
    s = lowess(res, matplotlib.dates.date2num(train["fecha_liq"]), frac=0.3)
    ax.plot(matplotlib.dates.num2date(s[:, 0]), s[:, 1], color=M.INK, linewidth=2)
    ax.axhline(0, color=M.INK_2, linestyle="--", linewidth=0.8)
    ax.xaxis.set_major_locator(matplotlib.dates.YearLocator(2))
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
    ax.set_xlabel("Fecha de liquidación")
    ax.set_ylabel("Residuos")
    ax.set_title("(c) Residuos en el tiempo", loc="left")
    M.coma_ejes(ax, "y")

    ax = axes[1, 1]  # (d) apalancamiento vs. residuo estudentizado; tamaño del punto = distancia de Cook
    tam = 5 + 250 * train["cook"] / train["cook"].max()
    ax.scatter(train["h"], train["r_est"], s=tam, color=M.COLORS["train"], alpha=0.35, linewidths=0, rasterized=True)
    at = train["atipico_lgd"]
    ax.scatter(train.loc[at, "h"], train.loc[at, "r_est"], s=30, facecolors="none", edgecolors=M.INK,
               linewidths=0.9, label=f"LGD atípica ({int(at.sum())})")
    ax.axvline(2 * p / n, color=M.INK_2, linestyle="--", linewidth=0.8)  # umbral de apalancamiento 2p/n
    for y0 in (-3, 3):
        ax.axhline(y0, color=M.INK_2, linestyle=":", linewidth=0.8)
    ax.set_xlabel("Apalancamiento (h)")
    ax.set_ylabel("Residuo estudentizado")
    ax.set_title("(d) Influencia (tamaño = Cook)", loc="left")
    ax.legend(frameon=False, fontsize=LETRA - 3, loc="upper right")
    M.coma_ejes(ax)

    fig.tight_layout(h_pad=1.2, w_pad=1.5)
    for ext in ("png", "pdf"):
        fig.savefig(f"{ruta}.{ext}", dpi=DPI)
    plt.close(fig)


def main():
    df = M.cargar()
    m, train, valid = ajustar(df)
    por_anio = error_por_anio(train, valid)
    comprobar(m, train, valid, por_anio)

    estilo = {"font.size": LETRA, "axes.titlesize": LETRA + 1, "axes.titleweight": "bold",
              "axes.spines.top": False, "axes.spines.right": False}
    with plt.rc_context(estilo):
        FIG_DIR.mkdir(parents=True, exist_ok=True)
        figura_validacion(train, valid, por_anio, FIG_DIR / "final_validacion")
        figura_diagnostico(m, train, FIG_DIR / "final_diagnostico_poster")

    print(f"Figuras: outputs/figures/final_validacion.(png|pdf) [{TAM_VALIDACION[0]} × {TAM_VALIDACION[1]} mm] y "
          f"final_diagnostico_poster.(png|pdf) [{TAM_DIAGNOSTICO[0]} × {TAM_DIAGNOSTICO[1]} mm], {DPI} ppp")


if __name__ == "__main__":
    main()
