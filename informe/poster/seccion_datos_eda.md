# Póster — Sección "Motivación, datos, EDA y transformaciones" (Rol 4: Diego)

Borrador para pegar en Canva. Condensa textos ya aprobados (introducción y secciones 2 y 3 del avance,
`informe/reportes_roles/rol2_eda.md` e `informe/decisiones.md`); no agrega interpretación nueva.
Cifras: `outputs/tables/flujo_muestral.csv` y `outputs/tables/eda_0*.csv`.
Figuras: `outputs/figures/poster/poster_eda_*.png` (o `.svg`).

---

## Motivación

Estimar la LGD es importante porque permite calcular cuánto se pierde al otorgar créditos hipotecarios cuando el
deudor deja de pagar.

**Pregunta.** ¿Qué características de originación del crédito y de la propiedad explican la pérdida dado el
incumplimiento (LGD) en las hipotecas de tasa fija originadas en 2007 y adquiridas por Freddie Mac?

## Datos

- **Fuente:** Freddie Mac, *Single-Family Loan-Level Dataset*, muestra de créditos originados en 2007
  (50.000 créditos; desempeño mensual hasta marzo de 2026). freddiemac.com/research/datasets/sf-loanlevel-dataset
- **Respuesta:** LGD = *Actual Loss* / *Zero Balance Removal UPB*: la fracción del saldo adeudado que se pierde al
  liquidar el crédito.
- **Población:** créditos liquidados con pérdida (venta a terceros, venta corta, venta de la propiedad recuperada o
  venta de cartera) y con pérdida informada: 4.043 créditos.
- **Predictores:** solo variables conocidas al otorgar el crédito; no se usan los componentes de la pérdida ni la
  fecha de liquidación (fuga de información).

**Limpieza (4.043 → 3.956 créditos)**
- Códigos de "no disponible" recodificados como faltantes; se excluyen 83 créditos sin DTI o sin puntaje y 4 de
  Puerto Rico (sin división censal).
- Estados agrupados en 9 divisiones censales; niveles con pocos casos unidos (canal, tipo de propiedad, unidades).
- **Partición temporal 80/20 por mes de liquidación:** entrenamiento 3.153 (2008–2014) y validación 803 (2015–2025).
  Todas las decisiones se toman solo con entrenamiento.

## Análisis exploratorio

**Figura: distribución de la LGD** (`poster_eda_1_distribucion_lgd`)
> Pie: Distribución de la LGD por tramo. Las líneas punteadas marcan LGD = 0 y LGD = 1.

- Cola hacia la derecha (media 0,541; mediana 0,522). El 1,9 % es negativa y el 8,3 % supera 1: son pérdidas reales
  y se mantienen.
- La validación es más dispersa (desv. est. 0,40 frente a 0,30) y tiene más LGD sobre 1 (14,9 % frente a 6,6 %):
  se espera un error mayor fuera de muestra.

**Figura: factores** (`poster_eda_3_factores`)
> Pie: LGD por ocupación, propósito y número de unidades, por tramo. La línea negra es la mediana.

- La LGD mediana es mayor en créditos de inversión (0,745 frente a 0,495 en vivienda principal), en refinanciamientos
  con retiro de efectivo (0,618 frente a 0,391 en compra) y en viviendas de 2 a 4 unidades (0,761 frente a 0,512).

**Figura: correlaciones** (`poster_eda_4_correlaciones`)
> Pie: Correlaciones de Pearson entre la LGD y los predictores numéricos (entrenamiento, n = 3.153).

- Correlaciones de la LGD débiles a moderadas (las mayores: seguro −0,33 y monto −0,31).
- El LTV está fuertemente correlacionado con el CLTV (0,85) y con el seguro (0,77): se usa el LTV y no el CLTV, y la
  colinealidad se revisa con el VIF.

## Transformaciones

**Figura: monto original** (`poster_eda_2_monto_log`)
> Pie: LGD frente al monto original en escala original y logarítmica (entrenamiento), con tendencia LOWESS.

- **Monto → log(monto):** la LGD baja con el monto, sobre todo en montos bajos. En escala logarítmica la relación es
  la más cercana a una recta (r = −0,36 frente a −0,31) y su coeficiente es más interpretable que con Box-Cox
  (λ = 0,35).
- **Seguro hipotecario:** vale 0 en dos tercios de los créditos (no admite log ni Box-Cox) → entra como porcentaje
  de cobertura (0 = sin seguro).
- **LTV:** su relación con la LGD no es monótona (sube hasta 70–80 % y luego baja), así que ninguna transformación la
  endereza; se aborda en la sección de modelos.
- **Resto** (puntaje, tasa, DTI): se mantienen en escala original; transformarlos no cambia su relación con la LGD.
