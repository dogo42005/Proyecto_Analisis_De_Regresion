# Reporte de rol — Hito 3: Diagnóstico y validación

Responsable: **Joaquín Ortuzar** · Póster final (martes 15-12-2026). En la plantilla y en el acta este rol figura como
"Rol 2"; en el plan del grupo es el rol 3. Modelo: M1 sin `con_seguro` (decisiones M y N).

## Qué hizo

1. **Revisión de las salidas del modelo final.** Se reajustó el modelo sin sobrescribir `outputs/` y se reprodujeron
   `final_05`, `final_08`, `final_09`, `final_11` y Breusch-Pagan.
2. **Figuras del póster** (`src/validacion.py`, nuevo; reutiliza `src/modelos.py` sin modificarlo). Antes de dibujar
   comprueba que sus cifras coincidan con `final_05`, `final_08` y `final_09`, y se detiene si no. PNG a 300 ppp y PDF:
   - `outputs/figures/final_validacion`: error medio por año y LGD observada vs. predicha (380 × 75 mm).
   - `outputs/figures/final_diagnostico_poster`: los 4 paneles de `final_diagnostico` en 2×2 (230 × 140 mm).
3. **Textos** de las secciones 6 y 7, pies de figura y limitaciones (abajo).

## Textos para el póster

### Sección 6 — Diagnóstico

- **Supuestos:** la varianza de los residuos no es constante (Breusch-Pagan, p < 0,001): su desviación estándar sube
  de 0,21 a 0,26 con el valor ajustado, un aumento moderado. Con errores robustos HC3, ninguno de los 25 coeficientes
  cambia de significancia al 5 %. La falta de normalidad está en las colas y, con n = 3.153, afecta poco esta inferencia.
- **Atípicos e influyentes:** ningún crédito domina el ajuste (Cook máximo 0,032). Sin las 21 LGD atípicas, los
  coeficientes de LTV y LTV² se reducen 19 % y 25 % en magnitud, pero conservan su signo. Se mantienen porque son
  pérdidas reales.
- **Multicolinealidad:** no es grave (VIF equivalente de LTV + LTV²: 2,8). El más alto es el del % de cobertura (6,3,
  bajo 10): como el seguro se exige sobre un LTV de 80 %, ambos efectos cuestan más de separar.

*Pie:* Diagnóstico del modelo final (3.153 créditos de entrenamiento). (a) Residuos vs. ajustados, con tendencia LOWESS.
(b) QQ-plot de los residuos estudentizados. (c) Residuos según la fecha de liquidación. (d) Apalancamiento vs. residuo
estudentizado; el tamaño es la distancia de Cook, los círculos negros son las 21 LGD atípicas y las líneas marcan 2p/n y ±3.

### Sección 7 — Validación

- **Fuera de muestra:** el modelo mejora modestamente a predecir siempre la media: RMSE de 0,359 contra 0,405 (−11 %) y
  R² fuera de muestra de 0,21. En promedio se equivoca en 28 puntos porcentuales de LGD, contra 32. Sirve más para
  identificar factores asociados a la pérdida que para predecir un crédito individual.
- **Sesgo temporal:** el modelo subestima la LGD en 2015–2017 (error medio +0,06; 72 % de los casos) y la sobreestima
  en 2018–2025 (−0,12), sobre todo en 2020 y 2021. El error medio total (+0,01) es bajo porque los signos se compensan.

*Pie:* Validación del modelo final. (a) Error medio (observado − predicho) por año de liquidación; el número es la
cantidad de créditos y la línea punteada separa entrenamiento y validación. (b) LGD observada vs. predicha en los 803
créditos de validación, con la recta y = x y el modelo nulo (media de entrenamiento).

### Limitaciones para las conclusiones del grupo

1. **Sesgo temporal:** el error cambia de signo según el año de liquidación; el modelo no debe usarse para
   liquidaciones futuras sin recalibrarlo.
2. **Capacidad predictiva modesta** (R² fuera de muestra de 0,21): identifica factores asociados a la LGD, pero no
   predice con precisión la pérdida de un crédito individual.

## Fuente de las cifras

| Cifras | Archivo en `outputs/tables/` |
|---|---|
| VIF equivalente por bloque | `final_03_vif.csv` |
| Cook máximo, LGD atípicas | `final_05_resumen_influencia.csv` |
| Cambio de LTV y LTV² sin las atípicas | `final_06_sensibilidad_atipicos.csv` |
| Breusch-Pagan, normalidad | `final_07_pruebas_supuestos.csv` |
| RMSE, MAE, error medio, R² fuera de muestra, modelo nulo | `final_08_errores.csv` |
| Error por año (2015–2017 y 2018–2025: promedio ponderado por n) | `final_09_error_por_anio.csv` |
| Significancia con HC3 | `final_10_errores_robustos_hc3.csv` |
| Desviación estándar de los residuos por quintil | `final_11_varianza_residuos.csv` |

**Pendiente:** pasar figuras y textos a Canva; coordinar la sección 6 con el párrafo de diagnóstico de Amelie
(notebook del Rol 1, celda 15); llevar las dos limitaciones a las conclusiones del grupo.

## Uso de IA

| Herramienta | Propósito | Parte del trabajo | Verificación |
|---|---|---|---|
| Claude Code | Programación | `src/validacion.py` y sus dos figuras. Joaquín eligió el contenido y el formato entre opciones propuestas por la IA | Comprobación automática contra `final_05`, `final_08` y `final_09`; revisión visual de las figuras |
| Claude Code | Aclaración de conceptos | Preguntas guía y explicación de cómo se lee cada prueba (Breusch-Pagan, HC3, Cook, GVIF, R² fuera de muestra), con las cifras y cálculos de apoyo para responder | Cifras contrastadas con `final_0*.csv` |
| Claude Code | Revisión y redacción | Joaquín respondió las preguntas; la IA señaló imprecisiones (lectura de HC3, RMSE leído como error promedio, desviación estándar vs. varianza, sesgo por año), que él aceptó, y condensó sus respuestas en las viñetas. Los pies de figura, descriptivos, los redactó la IA | Cada cifra contrastada con `outputs/tables/` |
