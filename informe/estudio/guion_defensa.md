# Guion de la defensa (5 minutos, 2 integrantes)

Basado en la versión del póster del 13-12 («Pérdida dado el incumplimiento en hipotecas (Freddie Mac)»).
El profesor elige al azar a 2 integrantes y el orden: **todos deben poder decir las dos partes.**
Cada parte dura unos 2:30 min (≈ 330 palabras). Entre corchetes: qué señalar en el póster.
Mensaje que pide el enunciado: **pregunta, modelo final y su validación.**

---

## Parte 1 — Pregunta, datos y exploración (secciones 1 a 3 del póster)

**Motivación y pregunta** [sección 1]
"Buenos días. Nuestro proyecto estudia la pérdida dado el incumplimiento, la LGD: cuando un deudor deja de pagar
su hipoteca, se vende la casa, y la LGD es la fracción de la deuda que no se recupera. Estimarla es importante
porque permite calcular cuánto se pierde al otorgar créditos hipotecarios.
Nuestra pregunta es: ¿qué características del crédito y de la propiedad, conocidas al momento de otorgarlo,
explican la LGD de las hipotecas originadas en 2007 y compradas por Freddie Mac?"

**Datos** [sección 2]
"Los datos son de Estados Unidos: vienen del *Single-Family Loan-Level Dataset* de Freddie Mac, la agencia que
compra hipotecas a los bancos de ese país. Es una base pública, citada al pie del póster. Usamos 50.000 hipotecas
originadas en 2007, con su historia hasta marzo de 2026, y nos quedamos con las que terminaron con pérdida: tras la
limpieza, 3.956. Solo usamos variables conocidas al dar el crédito, para no tener fuga de información. Y la
validación respeta el tiempo: ajustamos con los 3.153 créditos liquidados hasta 2014 y validamos con los 803
liquidados desde 2015."

**Exploración** [histograma de la sección 1]
"La LGD tiene cola hacia la derecha: el 1,9 % es negativa y el 8,3 % supera 1, es decir, se perdió más que la
deuda. No los excluimos porque son pérdidas reales. Además, la validación es más dispersa, así que esperábamos más
error fuera de muestra."
[boxplots de la sección 3] "Pierden más los créditos de inversión, los refinanciamientos con retiro de efectivo y
las viviendas de 2 a 4 unidades."

**Transformaciones** [viñetas de la sección 3]
"El monto lo usamos en logaritmo, porque así su relación con la LGD es más recta. El seguro hipotecario vale cero
en dos tercios de los créditos, así que no admite logaritmo y entra como porcentaje de cobertura. Y el LTV, que es
qué porcentaje del valor de la casa se prestó, tenía forma de loma: subía hasta 80 % y después bajaba. Eso no se
arregla con una transformación, así que lo abordamos en los modelos."

"Mi compañero/a va a contar los modelos y la validación."

---

## Parte 2 — Modelos, hallazgos, validación y conclusiones (secciones 4 a 8 del póster)

**Modelos competidores** [sección 4]
"Partimos del modelo lineal del avance, M0, y probamos seis competidores para entender la forma del LTV. Solo el
término cuadrático, M1, mejora el ajuste: la prueba F es significativa y tiene el menor AIC y BIC. Además, de M1
sacamos la indicadora de tener seguro, porque no aportaba: p de 0,64."

**Modelo final** [sección 5, tabla y figura]
"Este es el modelo final. Con lo demás constante: un crédito 10 % más grande se asocia a una LGD 0,017 menor,
porque los costos de liquidación son fijos. Más LTV, más LGD, pero cada vez menos, como muestra esta curva. Cada
10 puntos de cobertura del seguro, la LGD baja 0,078. Y más tasa, más LGD; más puntaje, menos."

**Hallazgo clave** [recuadro amarillo]
"Encontramos dos cosas. Primero, la caída de la pérdida sobre un LTV de 80 % no se debe al LTV, sino al seguro
hipotecario: al controlar por la cobertura, la LGD sube con el LTV y se aplana. Segundo, las propiedades de
inversión pierden más sobre todo por el tipo de crédito: su LGD promedio supera en 0,22 a la de viviendas
principales, pero al controlar por lo demás la diferencia baja a 0,05, porque suelen tener menor monto, mayor tasa
y menos seguro."

**Diagnóstico** [sección 6]
"En el diagnóstico no hay créditos influyentes y los VIF están bajo 10. La varianza no es constante y las colas
son algo pesadas, pero con errores robustos ninguna significancia cambia."

**Validación** [sección 7]
"En validación el error es 0,36, mejor que predecir siempre el promedio, que da 0,41, y explica el 21 % de la
variabilidad fuera de muestra. Pero el sesgo cambia en el tiempo: subestima en 2015–2016 y sobreestima desde 2020."

**Conclusiones** [sección 8]
"Concluimos que la LGD se asocia al monto, al LTV, a la cobertura del seguro y al riesgo del deudor. Pero hay dos
limitaciones: el error cambia de signo según el año de liquidación, así que el modelo no debe usarse para
liquidaciones futuras sin recalibrarlo; y su capacidad predictiva es modesta: identifica factores asociados a la
LGD, pero no predice con precisión casos individuales. Muchas gracias."

---

## Preguntas probables (cualquiera puede responder)

| Pregunta | Respuesta corta |
|---|---|
| ¿De dónde son los datos? | De **Estados Unidos**: Freddie Mac, *Single-Family Loan-Level Dataset*, créditos originados en 2007 (freddiemac.com/research/datasets/sf-loanlevel-dataset; público y gratuito, con registro). Freddie Mac es una empresa respaldada por el gobierno de EE. UU. que compra hipotecas a los bancos. Los créditos están en los 50 estados y DC, agrupados en 9 divisiones censales (se excluyó Puerto Rico, sin división). |
| ¿Qué es el LTV? | Monto del préstamo dividido por el valor de la casa. Más LTV = menos pie = menos colchón si la casa baja de precio. Sobre 80 % Freddie Mac exige seguro. |
| ¿Por qué no excluyeron las LGD fuera de [0, 1]? | Son pérdidas reales: calzan con la fórmula oficial en el 100 % de los casos. |
| ¿Por qué la partición es por fecha? | El curso exige que la validación sea el tramo más reciente; además evita usar el futuro para predecir el pasado. |
| ¿Por qué no usaron la fecha de liquidación? | No se conoce al otorgar el crédito: sería fuga de información. |
| ¿Por qué log del monto y no Box-Cox? | Box-Cox simetriza más, pero el log da una relación igual de lineal y un coeficiente interpretable. |
| ¿Por qué LTV y no CLTV? | Correlación 0,85; casi la misma relación con la LGD; el LTV es la hipoteca sobre la que Freddie Mac registra la pérdida. |
| ¿Qué es M0? | El modelo reducido del avance: OLS con 12 grupos de predictores (25 parámetros), sin DTI ni primer comprador. Los competidores M1–M6 son M0 más algo. |
| ¿Por qué sacaron la indicadora de seguro? | p = 0,64, AIC y BIC bajan sin ella, y repetía al % de cobertura (correlación 0,95) y a «LTV > 80» (0,99). |
| ¿Por qué la diferencia de inversión baja de 0,22 a 0,05? | Porque los créditos de inversión tienen menor monto, mayor tasa y menos seguro, y esas variables ya explican parte de su mayor pérdida. Lo que queda (0,05, p = 0,004) es el efecto de ser inversión con lo demás constante. |
| El VIF del LTV da más de 100, ¿no es un problema? | No: una variable y su cuadrado están correlacionadas por construcción; el VIF del bloque es 2,76. |
| ¿Qué es la prueba F? | Compara modelos anidados: ¿aportan las variables extra? p < 0,05 → sí. |
| ¿Qué significa el R² fuera de muestra de 0,21? | El modelo reduce en 21 % el error cuadrático de predecir siempre el promedio. |
| ¿Usaron IA? | Sí, Claude, para programar, mejorar la redacción y aclarar conceptos; el análisis y las conclusiones son del grupo (declaración entregada). |
