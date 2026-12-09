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
   `informe/poster/seccion_datos_eda.md`. **Pendiente:** motivación (Diego) y revisión del grupo.
3. **Declaración de uso de IA:** pendiente (primer borrador vie 11).

## Uso de IA

| Herramienta | Propósito | Parte del trabajo | Verificación |
|---|---|---|---|
| Claude Code | Programación | Función `figuras_poster` en `src/eda.py` (tamaño, letra y formato para póster) | Revisión visual de las 4 figuras (se corrigieron leyendas que tapaban datos y títulos superpuestos); cifras de las figuras contrastadas con `eda_0*.csv` (se ajustó el redondeo para que DTI = −0,10 coincida con los párrafos) |
| Claude Code | Aclaración de conceptos | Qué figuras respaldan cada decisión según la rúbrica; formatos para Canva | — |
| Claude Code | Redacción | Borrador de la sección del póster: la IA condensó textos ya aprobados por el grupo (avance y `rol2_eda.md`), sin interpretación nueva; la motivación queda para Diego | Cifras contrastadas con `flujo_muestral.csv` y `eda_0*.csv` |
