# Reporte de rol — Hito 3, Rol 4: Datos y EDA

Responsable: **Diego Olivares** · Póster final (martes 15-12-2026). Plan: `Plan_poster_final_LGD.pdf` (versión del 04-12).

## Qué hizo

1. **Figuras del EDA en calidad de póster** (09-12). Nueva función `figuras_poster` en `src/eda.py`; se generan con
   `python src/eda.py` en `outputs/figures/poster/` (PNG a 300 dpi y SVG, para Canva), a 25 cm de ancho (constante
   `ANCHO_CM`). Cuatro figuras, cada una respalda una decisión:
   - `poster_eda_1_distribucion_lgd`: respuesta = LGD original (A) y mayor dispersión en validación.
   - `poster_eda_2_monto_log`: log(monto) (H).
   - `poster_eda_3_factores`: ocupación, propósito y n.º de unidades (factores con mayor diferencia).
   - `poster_eda_4_correlaciones`: LTV en vez de CLTV (K) y colinealidad con el seguro.
   Selección de figuras: Diego. Mismas cifras que los pasos 1, 3, 4 y 5 ya aprobados (las tablas de
   `outputs/tables` no cambian al regenerar).
2. **Texto de la sección** "Motivación, datos, EDA y transformaciones": borrador en
   `informe/poster/seccion_datos_eda.md`. Motivación escrita por Diego el 13-12 (la IA mejoró la redacción).
3. **Declaración de uso de IA:** borrador en `informe/declaracion_uso_ia.md` (13-12), armado a partir de los
   registros de `informe/reportes_roles/`. **Pendiente:** completar las filas de diagnóstico (Rol 2) y póster (Rol 3)
   y que Joaquín revise la de datos y limpieza; luego, pasarla a PDF y subirla a Canvas con el póster.
4. **Decisión N** (11-12; la tomó el grupo y queda a nombre de Diego): se saca la indicadora de seguro (`con_seguro`)
   del modelo final. Se cambió `MODELO_FINAL` en `src/modelos.py`, se agregó el modelo final a
   `src/modelos_competidores.py`, se regeneraron las salidas `final_*` y `comp_01`, y se actualizaron el notebook del
   Rol 1 (solo cifras), el script de la plantilla, el acta, `rol1_poster.md`, la sección de este rol y el resumen de
   estudio. Detalle en `informe/decisiones.md` (decisión N).

## Uso de IA

| Herramienta | Propósito | Parte del trabajo | Verificación |
|---|---|---|---|
| Claude Code | Programación | Función `figuras_poster` en `src/eda.py` (tamaño, letra y formato para póster) | Revisión visual de las 4 figuras (se corrigieron leyendas que tapaban datos y títulos superpuestos); cifras de las figuras contrastadas con `eda_0*.csv` (se ajustó el redondeo para que DTI = −0,10 coincida con los párrafos) |
| Claude Code | Aclaración de conceptos | Qué figuras respaldan cada decisión según la rúbrica; formatos para Canva | — |
| Claude Code | Redacción | Borrador de la sección del póster: la IA condensó textos ya aprobados por el grupo (avance y `rol2_eda.md`), sin interpretación nueva; la motivación queda para Diego | Cifras contrastadas con `flujo_muestral.csv` y `eda_0*.csv` |
| Claude Code | Redacción | Motivación del póster: Diego escribió la idea («es importante porque permite calcular la pérdida de dar créditos») y la IA mejoró la redacción sin agregar contenido | Comparada con el texto original de Diego |
| Claude Code | Redacción | Borrador de la declaración de uso de IA: la IA ordenó en una página los registros que cada integrante dejó en su reporte de rol, sin agregar usos no registrados | Cada fila contrastada con `rol1_datos.md`, `rol2_eda.md`, `rol3_modelos.md`, `rol1_poster.md` y este reporte |
| Claude Code | Redacción | Guion de la defensa (`informe/estudio/guion_defensa.md`, material de ensayo, no se entrega): la IA ordenó para exponer en voz alta textos e interpretaciones ya aprobados por el grupo; el cierre de las conclusiones queda para el grupo | Cifras contrastadas con `outputs/` y con el póster |
| Claude Code | Redacción | Resumen de estudio `informe/estudio/resumen_proyecto.pdf` (material para la defensa, no se entrega): reúne decisiones e interpretaciones ya aprobadas y explica conceptos | Cifras contrastadas con `outputs/` |
| Claude Code | Aclaración de conceptos y programación | Decisión N: la IA calculó la comparación de M1 con y sin `con_seguro` (F, AIC, BIC, validación, VIF, correlaciones) y explicó por qué la indicadora repite a `mi_pct` y a «LTV > 80 %»; la decisión la tomó el grupo. Luego aplicó el cambio en el código y actualizó cifras y textos | Scripts vueltos a correr; cifras contrastadas con `final_0*.csv` y `comp_01_comparacion.csv` |
