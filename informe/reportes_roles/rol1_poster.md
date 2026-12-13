# Reporte de rol — Hito 3, Rol 1: Modelos y modelo final

Responsable: **Amelie Ramírez** · Póster final (martes 15-12-2026). Responde a las observaciones 2 y 3 del profesor
sobre el avance (el LTV no es monótono y el modelo lo trataba como lineal).

## Qué hizo

1. **Modelos competidores** (09-12). Nuevo `src/modelos_competidores.py` y notebook
   `notebooks/rol1_modelos_competidores.ipynb`. Sobre el reducido lineal del Hito 2 (M0) se comparan M1 (+ LTV²),
   M2 (+ tramo LTV > 80), M3 (+ tramo × con seguro), M4 (+ tramo × % seguro), M5 (+ ocupación × LTV) y
   M6 (+ LTV² + ocupación × LTV), con prueba F anidada, AIC/BIC y RMSE/MAE de validación. Ajuste solo con
   entrenamiento (n = 3.153); validación con los 803 más recientes. Salidas: `outputs/tables/comp_01` a `comp_03`,
   `outputs/figures/comp_efecto_ltv.(png|pdf)`.
2. **Modelo final M1** (propuesta 09-12, confirmada por el grupo 10-12; decisión M en `informe/decisiones.md`).
   `src/modelos.py` acepta `--final` y `--formula` para reproducir el diagnóstico y la validación del modelo final
   (`outputs/tables/final_01` a `final_11`, `outputs/figures/final_diagnostico.png`).
3. **Figura del efecto del LTV en M1** (11-12): función `figura_efecto_final` en `src/modelos_competidores.py`;
   efecto parcial centrado en LTV 80 con banda de IC 95 % (varianza a partir de la covarianza de LTV y LTV²).
   Salida: `outputs/figures/final_efecto_ltv.(png|pdf)`. La tabla `comp_01_comparacion.csv` no cambia al regenerar.
4. **Textos del póster** (bloques «Modelos competidores y selección» y «Modelo final»): selección del modelo,
   diagnóstico rápido de M1, interpretación de coeficientes y pie de la figura. Quedan en las celdas 15 a 18 del
   notebook y en el diseño de Canva.
5. **Plantilla del póster** (A0): `informe/poster/build_plantilla_poster.py` y `plantilla_poster_base.pdf`
   (versión 5, azul navy, pensada para impresión), importada a Canva para edición del grupo.
6. **Indicadora de seguro** (11-12): comparación de M1 con y sin `con_seguro` (F = 0,22; p = 0,64; AIC y BIC
   menores sin ella; validación igual). Primero se anotó que se mantenía (decisión J), pero ese mismo día se decidió
   **sacarla** (decisión N, Diego Olivares; registrada en `decisiones.md`). El modelo final es M1 sin `con_seguro`
   (`MODELO_FINAL` en `src/modelos.py`); se regeneraron `final_01` a `final_11`, `final_diagnostico`,
   `final_efecto_ltv` y `comp_01_comparacion.csv` (fila nueva del modelo final), y se actualizaron las cifras de las
   celdas 7 y 15 a 18 del notebook y el script de la plantilla (ecuación, tabla de coeficientes y viñeta del seguro).

7. **Textos tras la decisión N** (12-12): celda nueva «Exclusión de la indicadora de seguro» en el notebook y viñeta
   del seguro reescrita (notebook y póster). Póster en Canva actualizado al modelo final (ecuación, tabla de
   coeficientes, interpretación, figura, pie, Selección y cifras de validación).

**Pendiente:** el recuadro «Hallazgo clave» lo redacta el grupo.

## Uso de IA

| Herramienta | Propósito | Parte del trabajo | Verificación |
|---|---|---|---|
| Claude | Programación | `src/modelos_competidores.py` (fórmulas M0–M6, tabla de comparación, conteos, figuras `comp_efecto_ltv` y `final_efecto_ltv`) y opción `--final`/`--formula` de `src/modelos.py`. Qué modelos comparar lo definió Amelie a partir de las observaciones del profesor | Se reprodujeron las tablas al volver a correr los scripts (mismo `comp_01` antes y después de agregar la figura); vértice de M1 (LTV ≈ 98,5) comprobado a mano con β₁ y β₂; revisión visual de las figuras (se corrigió una etiqueta que tapaba la línea del vértice) |
| Claude | Programación | Comparación de M1 con y sin `con_seguro` (script de análisis puntual, no versionado) | Mismos valores de M1 que `final_02_coeficientes.csv`; p de la prueba F igual al p de la t de `con_seguro` (0,64) |
| Claude | Programación / diseño | Plantilla del póster (reportlab) y ediciones de texto y posición en Canva | Revisión visual del PDF y del diseño en Canva (texto dentro de cada bloque, tamaño A0 = 841 × 1189 mm) |
| Claude | Aclaración de conceptos | Lectura de la prueba F, AIC/BIC, RMSE/MAE; efecto marginal de un término cuadrático; IC de un efecto parcial; selección post hoc; qué pide la rúbrica para «Modelamiento y selección» | — |
| Claude | Redacción (selección y diagnóstico) | Textos «Modelos competidores y selección» y diagnóstico rápido de M1: Amelie escribió las respuestas y la IA las ordenó y mejoró la redacción | Cifras contrastadas con `comp_01_comparacion.csv` y `final_0*.csv`; la IA señaló afirmaciones que no calzaban con los datos (p. ej., que F/AIC/BIC no son medidas de validación y que la heterocedasticidad y la no normalidad persisten) y Amelie las corrigió |
| Claude | Redacción (interpretación de coeficientes) | Bloque «Modelo final»: las ideas son de Amelie; la IA redactó la versión formal.  | Cada coeficiente, error estándar y valor p contrastado con `final_02_coeficientes.csv` |
| Claude Code (sesión de Diego, 11-12) | Programación y actualización de cifras | Decisión N (la tomó el grupo; queda a nombre de Diego): `MODELO_FINAL` sin `con_seguro` en `src/modelos.py`; fila del modelo final en `src/modelos_competidores.py` (F contra M1, porque no contiene a M0) y figura `final_efecto_ltv` con el modelo final; script de la plantilla sin `con_seguro`. En las celdas 15 a 18 del notebook se actualizaron solo las cifras y la mención a la indicadora; la interpretación de Amelie no se cambió | Scripts vueltos a correr; cada cifra nueva contrastada con `final_0*.csv` y `comp_01_comparacion.csv`; el vértice (98,0) y los efectos marginales del LTV se calcularon con los coeficientes sin redondear |
| Claude | Redacción (pie de figura) | Pie de la figura del LTV: borrador de Amelie; la IA pulió la redacción | Contrastado con la figura y con los conteos de LTV en entrenamiento |
| Claude | Registro | Entradas de la decisión M en `informe/decisiones.md`, a partir de lo que informó Amelie sobre los acuerdos del grupo | Revisado por Amelie |
| Claude | Redacción (exclusión de `con_seguro`) | Celda «Exclusión de la indicadora de seguro»: ideas de Amelie (F/AIC/BIC y coherencia con selecciones anteriores, información repetida, precisión); la IA corrigió la redacción de la versión formal | Cifras contrastadas con `comp_01_comparacion.csv`, `final_02_coeficientes.csv` y `final_03_vif.csv` |
| Claude | Aclaración de conceptos y redacción (seguro) | Base teórica del % de cobertura (definición del MI %, cálculo de la *Actual Loss* con MI Recoveries, según la guía de usuario de Freddie Mac); viñeta del seguro: idea de Amelie | Definiciones verificadas en `data/raw/general_user_guide_july_2026.pdf`; β, IC y distribución de `mi_pct` contrastados con `final_02` y los datos de entrenamiento |
| Claude | Diseño (Canva) | Actualización del póster al modelo final sin `con_seguro`: ecuación, tabla de coeficientes, cifras de interpretación, figura, pie, viñeta de Selección y cifras de validación | Cada cifra contrastada con `final_02`, `final_08` y `comp_01`; revisión visual del diseño (texto dentro de cada bloque) |
| Claude | Redacción (diagnóstico) | Párrafo de diagnóstico del modelo final (celda 15): texto original de Amelie; la IA lo actualizó al modelo sin indicadora (VIF del % de cobertura, estabilidad sin atípicos) y quitó lo que ya no aplicaba; reemplaza la nota del 11-12 | Cifras contrastadas con `final_03_vif.csv`, `final_06_sensibilidad_atipicos.csv`, `final_07` y `final_10` (ninguna significancia cambia con HC3) |
