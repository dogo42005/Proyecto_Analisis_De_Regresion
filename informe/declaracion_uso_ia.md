# Declaración de uso de Inteligencia Artificial

**Proyecto:** Pérdida dado el incumplimiento (LGD) en hipotecas de tasa fija originadas en 2007 (Freddie Mac)
**EYP2307 Análisis de Regresión, 2026-2 · Integrantes:** Diego Olivares, Amelie Ramírez, Enzo Balboni y Joaquín Ortuzar

**Herramienta:** Claude (Anthropic), en su versión de programación (Claude Code) y en chat.

**Criterio del grupo.** Usamos la IA solo para programar y depurar código, mejorar la redacción de textos que
escribimos nosotros y aclarar conceptos. Las decisiones estadísticas, la interpretación de los resultados y las
conclusiones son del grupo: cada decisión quedó registrada con su autor en `informe/decisiones.md`, y cada integrante
registró su uso de IA en `informe/reportes_roles/`. Para interpretar, la IA nos hacía preguntas guía o cuestionarios;
nosotros respondíamos con nuestras palabras y la IA solo avisaba cuando una respuesta no calzaba con los datos.

| Parte del trabajo | Propósito | Uso concreto | Verificación realizada |
|---|---|---|---|
| Datos y limpieza | Programación y depuración | Scripts de carga, unión y limpieza (`build_dataset.py`, `prepare_model_data.py`), con las reglas que definió el grupo; comparación entre versiones de los datos de Freddie Mac | 12 verificaciones automáticas en el script; fórmula de la pérdida comprobada en el 100 % de los créditos; cifras del flujo muestral reproducidas de forma independiente |
| Análisis exploratorio y transformaciones | Programación; aclaración de conceptos | Gráficos y tablas del EDA (`eda.py`); explicación de asimetría, correlación, LOWESS, regla del logaritmo y Box-Cox | Revisión visual de cada gráfico; cifras de los textos contrastadas con las tablas de `outputs/` |
| Modelos y selección | Programación; aclaración de conceptos | Búsqueda de subconjuntos, modelos competidores y modelo final (`seleccion_modelos.py`, `modelos_competidores.py`, `modelos.py`); explicación de prueba F, AIC/BIC y efectos de un término cuadrático | Prueba F verificada con `statsmodels`; scripts vueltos a correr con resultados idénticos; vértice del LTV comprobado a mano |
| Diagnóstico y validación | Programación; aclaración de conceptos | Residuos, QQ-plot, VIF/GVIF, Cook, errores robustos y error de validación por año; explicación de cada supuesto | Cifras contrastadas con las tablas `final_*`; **[Rol 2: completar]** |
| Textos del avance y del póster | Mejora de redacción | Redacción final de textos cuyas ideas e interpretación escribimos nosotros (respuestas a cuestionarios y preguntas guía); condensación de párrafos ya aprobados | Cada cifra contrastada con `outputs/`; la IA señaló afirmaciones que no calzaban y las corregimos nosotros |
| Diseño del póster | Programación | Figuras en calidad de impresión y plantilla base del póster; **[Rol 3: completar]** | Revisión visual a tamaño A0 |

**Usos que declaramos aparte, por transparencia:**
- La IA nos presentó **alternativas metodológicas con sus ventajas y desventajas** (por ejemplo, cómo tratar los
  valores de LGD fuera de [0, 1] o una variable con muchos ceros). La elección la hizo el grupo en cada caso.
- La IA **revisó el trabajo de otros roles**: volvió a correr los scripts y recalculó las cifras, y así detectó
  errores que el grupo corrigió.
- La IA armó un **resumen de estudio** del proyecto para preparar la defensa; no forma parte de la entrega.
- **[Joaquín: revisar la fila de datos y limpieza según lo registrado en `rol1_datos.md`.]**

Ninguna referencia bibliográfica fue generada por la IA sin verificar: las fuentes citadas son la base de datos de
Freddie Mac, su guía de usuario (julio 2026) y el mapa de divisiones del U.S. Census Bureau.

---

**Nota para el pie del póster:**

> *Uso de IA: se utilizó Claude (Anthropic) como apoyo en programación, mejora de redacción y aclaración de
> conceptos; el análisis y las conclusiones son de autoría del grupo.*
