# Defensa oral del póster: guía de estudio

**¿Qué explica la pérdida en hipotecas que caen en incumplimiento?** · EYP2307 · martes 15-12, 08:20 ·
5 minutos de exposición + preguntas

**Cómo usar esta guía.** El profesor elige al azar a 2 integrantes y el orden en que hablan; las preguntas pueden
caer en cualquiera. Por eso el guion está partido en dos mitades de ~2,5 minutos: **Persona A (bloques 1 a 4)** y
**Persona B (bloques 5 a 8)**, y **todos deben poder decir las dos.** Mientras hablas, apunta al bloque del póster.

**Fuentes y uso de IA.** Todo sale de textos y decisiones ya aprobados por el grupo: el póster en Canva (versión del
13-12), `informe/decisiones.md` (decisiones A a N), los reportes de rol y las tablas de `outputs/`. Claude ordenó ese
material en guion y preguntas y explicó conceptos; no agrega análisis ni conclusiones nuevas. Va declarado en el
Uso de IA.

---

## 1. Guion de la exposición (5 min)

Unas 330 palabras por persona: a ritmo normal (~130 por minuto) son ~2:30 cada una. **Ensayen con cronómetro;** si
se pasan, recorten primero las cifras entre paréntesis. El cambio de persona es al pasar de los modelos
competidores al modelo final.

### Persona A · bloques 1 a 4 del póster (~2:30)

**Motivación y pregunta · ~25 s** [bloque 1]

Buenos días. Estimar la LGD, la pérdida dado el incumplimiento, es importante porque permite calcular cuánto se
pierde al otorgar créditos hipotecarios cuando el deudor deja de pagar.
Nuestra pregunta es: **¿qué características de originación del crédito y de la propiedad explican la LGD en
hipotecas de tasa fija originadas en 2007 y adquiridas por Freddie Mac?**

**Datos · ~35 s** [bloque 2]

Los datos son de **Estados Unidos:** la base pública *Single-Family Loan-Level Dataset* de Freddie Mac. La LGD es
la pérdida dividida por el saldo al liquidar el crédito. Tomamos los créditos liquidados con pérdida informada y,
tras la limpieza, quedan **3.956.** Usamos solo predictores que se conocen **al otorgar el crédito.** Como hay
orden temporal, la partición 80/20 es por fecha de liquidación: **entrenamiento 3.153 (2008–2014)** y **validación
803 (2015–2025).** Todas las decisiones se tomaron mirando solo entrenamiento.

**EDA y transformaciones · ~45 s** [bloques 1 y 3]

La LGD tiene cola hacia la derecha. Hay casos bajo 0 y sobre 1, pero son pérdidas reales y se mantienen. La
validación es más dispersa (desv. est. 0,40 vs. 0,30), así que esperábamos más error fuera de muestra. La LGD es
mayor en créditos de inversión, refinanciamientos con retiro de efectivo y viviendas de 2 a 4 unidades.
Transformaciones: el **monto va en logaritmo,** porque la relación queda más recta y el coeficiente se lee en
cambios porcentuales. El **seguro** vale 0 en dos tercios de los créditos, así que entra como porcentaje de
cobertura. Y el **LTV no es monótono:** la LGD sube hasta 70–80 % y luego baja; ninguna transformación lo arregla.

**Modelos competidores y selección · ~45 s** [bloque 4]

Por eso, sobre el modelo reducido del avance, M0, comparamos 6 competidores para estudiar la forma del LTV: un
término cuadrático, tramos sobre 80 %, interacciones con el seguro y con la ocupación. La prueba F, el AIC y el BIC
favorecen a **M1, que agrega LTV²** (F = 13,7; p < 0,001). Los tramos no aportan porque repiten la información del
seguro, y la interacción con la ocupación no es significativa. En validación ningún modelo se distingue. Además, de
M1 sacamos la indicadora de tener seguro: no aportaba (p = 0,64) y al sacarla bajan el AIC y el BIC.
*[pasa la palabra]*

### Persona B · bloques 5 a 8 del póster (~2:30)

**Modelo final · ~45 s** [bloque 5, tabla y figura]

Cada efecto se lee manteniendo constantes las demás variables. **Monto:** un crédito 10 % más grande se asocia a
una LGD 0,017 menor, coherente con costos de liquidación fijos. **LTV:** la LGD aumenta con el LTV, pero cada vez
menos; dentro del rango de los datos nunca baja. **Seguro:** cada 10 puntos de cobertura, la LGD es 0,078 menor,
porque lo que paga la aseguradora se descuenta de la pérdida. **Riesgo del deudor:** más tasa, más LGD; más
puntaje, menos LGD.

**Hallazgo clave · ~30 s** [recuadro ★]

Encontramos dos cosas. Primero, la caída de la pérdida sobre un LTV de 80 % se asocia al seguro hipotecario, no al
LTV: al controlar por la cobertura, la LGD aumenta con el LTV y se aplana. Segundo, las propiedades de inversión
pierden más sobre todo por el tipo de crédito: su LGD promedio supera en 0,22 a la de viviendas principales, pero
al controlar por lo demás la diferencia baja a 0,05, porque suelen tener menor monto, mayor tasa y menos seguro.

**Diagnóstico y validación · ~40 s** [bloques 6 y 7]

No hay multicolinealidad grave (VIF máximo 6,3) ni casos influyentes (Cook máximo 0,03). Persisten
heterocedasticidad y colas pesadas, pero con errores robustos ninguna significancia cambia.
En los 803 créditos más recientes el RMSE es **0,359,** mejor que el modelo nulo (0,405), con un R² fuera de
muestra de 0,21. El error es mayor que en entrenamiento y hay sesgo por año: subestima en 2015–2016 y sobreestima
en 2020–2021.

**Conclusiones · ~30 s** [bloque 8]

La LGD se asocia al monto, al LTV, a la cobertura del seguro y al riesgo del deudor. Hay dos limitaciones: el error
cambia de signo según el año de liquidación, así que el modelo no debe usarse para liquidaciones futuras sin
recalibrarlo; y su capacidad predictiva es modesta: identifica factores asociados a la LGD, pero no predice con
precisión casos individuales. Muchas gracias.

---

## 2. Cifras que hay que saberse

| Tema | Cifra | De dónde sale |
|---|---|---|
| Base | 50.000 créditos 2007 (EE. UU.) → 4.043 con pérdida → 3.956 tras limpieza (−83 sin DTI o puntaje, −4 Puerto Rico) | `flujo_muestral.csv` |
| Partición | Entrenamiento 3.153 (2008–14) · validación 803 (2015–25) | Decisión F3 |
| LGD | Media 0,541; mediana 0,522; 1,9 % negativa; 8,3 % sobre 1 | `eda_01` |
| Selección | M1: F = 13,70 (p = 0,0002); AIC −70,6; BIC 86,9 (M0: −58,8 y 92,6) | `comp_01` |
| Sin indicadora | F = 0,22 (p = 0,64); AIC −72,4; BIC 79,0 | Decisión N |
| log(monto) | β = −0,177 → −0,017 por cada 10 % más de monto | `final_02` |
| LTV / LTV² | 0,0209 / −0,00011 → +0,008 por punto en LTV 60, ≈ 0 en 95; vértice 98,0 | `final_02` |
| % cobertura | β = −0,0078 por punto → −0,078 por cada 10 puntos (IC −0,094 a −0,063) | `final_02` |
| Tasa / puntaje | +0,057 por punto porcentual / −0,033 por cada 100 puntos | `final_02` |
| Inversión | LGD promedio +0,22 vs. vivienda principal; con lo demás constante +0,047 (p = 0,004) | `final_02` |
| Ajuste | R² 0,378 (R² aj. 0,374) en entrenamiento; 25 parámetros | `final_01` |
| Diagnóstico | VIF máx. 6,3 (% cobertura); bloque LTV 2,8 · BP p < 0,001 · 16 \|r\| > 3 · Cook máx. 0,032 · HC3: 0 cambios | `final_03` a `final_10` |
| Validación | RMSE 0,3594 · MAE 0,2783 · R² fuera de muestra 0,214 · nulo RMSE 0,4053 · entrenamiento RMSE 0,2373 | `final_08` |

---

## 3. Banco de preguntas probables

Respuestas cortas (2–3 frases) basadas en las decisiones del grupo: primero la respuesta directa, después el porqué.

### Datos y partición

**¿De dónde son los datos?**
De Estados Unidos: el *Single-Family Loan-Level Dataset* de Freddie Mac, créditos originados en 2007, público y
gratuito (freddiemac.com/research/datasets/sf-loanlevel-dataset). Freddie Mac es una empresa respaldada por el
gobierno de EE. UU. que compra hipotecas a los bancos. Los créditos están en los 50 estados y DC, agrupados en 9
divisiones censales.

**¿Por qué no truncaron la LGD a [0, 1]?**
Porque los valores fuera de ese rango son pérdidas reales: la fórmula de la guía de Freddie Mac calza en el 100 % de
los casos (decisión A). Truncar cambiaría lo que se mide.

**¿Por qué la partición es temporal y no aleatoria?**
El enunciado lo pide cuando hay estructura temporal: la validación debe ser el tramo más reciente. Así medimos cómo
predice el modelo en un periodo que no vio, que es como se usaría en la práctica.

**¿Por qué no usaron la fecha de liquidación como predictor?**
Porque no se conoce al otorgar el crédito: usarla sería fuga de información (observación 4 del profesor).

**¿Qué pasa con los 83 créditos excluidos?**
Les faltaba DTI o puntaje y se usaron casos completos (decisión E). Los sin DTI probablemente tienen DTI muy alto,
así que no faltan al azar; su LGD es parecida al resto (p ≥ 0,75), pero se reporta como limitación.

### EDA y transformaciones

**¿Qué es el LTV?**
El monto del préstamo dividido por el valor de la casa. Más LTV es menos pie del deudor y menos colchón si la casa
baja de precio. Sobre 80 % Freddie Mac exige seguro hipotecario.

**¿Por qué log(monto) y no Box-Cox?**
Box-Cox deja el monto más simétrico, pero la simetría de un predictor no es un supuesto del modelo lineal. Con log la
relación con la LGD es igual o más recta (r = −0,36) y el coeficiente se interpreta en cambios porcentuales
(decisión H).

**¿Por qué no transformaron la respuesta?**
La LGD tiene valores menores o iguales a 0, así que no admite log ni Box-Cox directo (decisión C).

**¿Por qué LTV y no CLTV?**
Están muy correlacionados (0,85) y su relación con la LGD es casi igual. El LTV describe la hipoteca donde Freddie
Mac registra la pérdida y es la variable con la que se exige el seguro (decisión K).

**¿Qué hicieron con los atípicos?**
Los 21 atípicos de LGD se mantienen porque son pérdidas reales (decisión G). En el diagnóstico no son influyentes
(Cook máximo 0,032) y al sacarlos los coeficientes principales mantienen su signo.

### Modelos y selección

**¿Qué es M0?**
El modelo reducido del avance: regresión lineal con 12 grupos de predictores (25 parámetros), sin DTI ni primer
comprador. Los competidores M1 a M6 son M0 más algo.

**¿Por qué LTV² y no tramos sobre 80 %?**
Con la prueba F, el AIC y el BIC, el cuadrático es el único que mejora el ajuste. Los tramos no aportan porque sobre
80 % casi todos tienen seguro: repiten esa información y solo hay 13 créditos sin seguro para comparar.

**Si en validación M1 no gana, ¿por qué elegirlo?**
No gana, pero tampoco pierde (RMSE 0,3595 vs. 0,3587). Se elige por la F, el AIC y el BIC en entrenamiento y porque
responde a la observación del profesor de que el LTV no es lineal.

**¿Por qué sacaron la indicadora de seguro?**
No aportaba (F = 0,22; p = 0,64), al sacarla bajan el AIC y el BIC y la validación no cambia. Repetía al % de
cobertura: vale 1 exactamente cuando la cobertura es mayor que 0 (correlación 0,95). Sin ella, el VIF de la
cobertura baja de 17,9 a 6,3 (decisión N).

**¿Por qué sacaron el DTI y primer comprador?**
En el Hito 2 se compararon todos los subconjuntos: el reducido sin ellos estaba entre los mejores por AIC y BIC, la
prueba F no los rechaza (p = 0,12) y en validación predicen igual (decisión L).

**¿Probaron interacciones?**
Sí: tramo × seguro, tramo × % de cobertura y ocupación × LTV. Ninguna fue significativa (p ≥ 0,32), y hay pocos
créditos de inversión y segunda vivienda para estimarlas con precisión.

### Interpretación

**¿Qué significa el vértice en LTV 98?**
Es donde el efecto marginal del LTV llega a 0. Como está casi en el borde de los datos (máximo 100), dentro del
rango observado la LGD nunca baja con el LTV: solo sube cada vez menos.

**El EDA mostraba que la LGD bajaba sobre 80 %, pero el modelo dice que sube. ¿Por qué?**
Esa caída no era del LTV, sino del seguro, que Freddie Mac exige sobre 80 %. Al controlar por la cobertura, la caída
desaparece y el efecto propio del LTV es positivo.

**¿Por qué la diferencia de inversión baja de 0,22 a 0,05?**
Porque los créditos de inversión tienen menor monto, mayor tasa y menos seguro, y esas variables ya explican parte de
su mayor pérdida. Lo que queda (0,047; p = 0,004) es el efecto de ser inversión con lo demás constante.

**¿Por qué el seguro reduce la LGD?**
En los datos, la pérdida se calcula descontando lo que paga la aseguradora (MI Recoveries). A más cobertura, más se
descuenta y menor es la LGD.

**¿Estos efectos son causales?**
No: los datos son observacionales, así que son asociaciones manteniendo constantes las demás variables del modelo.

### Diagnóstico y validación

**Hay heterocedasticidad: ¿qué hicieron?**
Breusch-Pagan la detecta (p < 0,001): la dispersión de los residuos crece con el valor ajustado. Los estimadores
siguen siendo insesgados, pero los errores estándar clásicos no son confiables; con errores robustos HC3 ninguna
significancia cambia.

**Los residuos no son normales: ¿invalida la inferencia?**
No del todo: con n = 3.153 los estimadores son aproximadamente normales aunque los residuos no lo sean. Igual se
reporta como limitación y se lee la inferencia con precaución.

**El VIF del LTV y del LTV² da más de 100: ¿no es un problema?**
No: una variable y su cuadrado están correlacionadas por construcción. Lo que importa es el VIF del bloque, 2,8.

**¿Qué es el R² fuera de muestra de 0,214?**
Compara el error del modelo en validación con el de predecir siempre la LGD promedio de entrenamiento (modelo nulo):
el modelo reduce ese error cuadrático en 21 %. En entrenamiento el R² es 0,38.

**¿Por qué el error en validación es mayor?**
La validación es más dispersa y de otro contexto (2015–2025 frente a la crisis 2008–2014). El modelo subestima en
2015–2016, sobreestima en 2020–2021, y en los últimos años hay muy pocos créditos.

### Uso de IA

**¿Cómo usaron IA?**
Usamos Claude (Anthropic) solo para programar y depurar código, mejorar la redacción de textos que escribimos
nosotros y aclarar conceptos. Las decisiones estadísticas, la interpretación y las conclusiones son del grupo: cada
decisión quedó registrada con su autor en `decisiones.md` y cada integrante registró su uso en su reporte de rol.

**¿Cómo verificaron lo que hizo la IA?**
Volvimos a correr los scripts y obtuvimos los mismos resultados, contrastamos cada cifra de los textos con las tablas
de `outputs/` y verificamos la prueba F con `statsmodels`. Para interpretar, la IA nos hacía preguntas guía;
respondíamos con nuestras palabras y solo avisaba si algo no calzaba con los datos.

**¿La IA tomó alguna decisión metodológica?**
No. A veces nos mostró alternativas con sus ventajas y desventajas (por ejemplo, cómo tratar la LGD fuera de [0, 1] o
una variable con muchos ceros), pero la elección la hizo el grupo. Tampoco generó referencias: las fuentes son la
base de Freddie Mac, su guía de usuario y el mapa de divisiones del Census Bureau.

---

**Consejos para la defensa.** Responder primero en una frase y después dar el número que lo respalda. Si no sabes
algo, decir qué se hizo y dónde está (por ejemplo, «eso lo decidimos con la prueba F; el detalle está en el bloque de
selección»). Usar siempre «manteniendo constantes las demás variables» al interpretar un coeficiente.
