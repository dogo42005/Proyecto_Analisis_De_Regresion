# Guion de la defensa (5 minutos, 2 integrantes)

El profesor elige al azar a 2 integrantes y el orden: **todos deben poder decir las dos partes.**
Cada parte dura unos 2:30 min (≈ 330 palabras). Entre corchetes: qué señalar en el póster.
Mensaje que pide el enunciado: **pregunta, modelo final y su validación.**

---

## Parte 1 — Pregunta, datos y exploración (secciones 1 a 3 del póster)

**Motivación y pregunta** [sección 1]
"Buenos días. Nuestro proyecto estudia la pérdida dado el incumplimiento, la LGD: cuando un deudor deja de pagar
su hipoteca, el banco vende la casa, y la LGD es la fracción de la deuda que no se recupera. Estimarla es importante
porque permite calcular cuánto se pierde al otorgar créditos hipotecarios.
Nuestra pregunta es: ¿qué características del crédito y de la propiedad, conocidas al momento de otorgarlo,
explican la LGD de las hipotecas originadas en 2007 y compradas por Freddie Mac?"

**Datos** [sección 2]
"Los datos son de **Estados Unidos**: vienen del *Single-Family Loan-Level Dataset* de Freddie Mac, la agencia
que compra hipotecas a los bancos de ese país. Es una base pública y gratuita, citada al pie del póster. Usamos la
muestra de 50.000 hipotecas originadas en 2007, con su historia mensual hasta marzo de 2026.
Nos quedamos con los que terminaron en una venta con pérdida informada: 4.043. Tras la limpieza quedan 3.956:
sacamos 83 sin DTI o sin puntaje y 4 de Puerto Rico. Solo usamos variables conocidas al dar el crédito, para no
tener fuga de información. Y la validación respeta el tiempo: ajustamos con los créditos liquidados entre 2008 y
2014, que son 3.153, y validamos con los 803 liquidados desde 2015."

**Exploración** [histograma de la sección 1]
"La LGD tiene cola hacia la derecha: el 1,9 % es negativa y el 8,3 % supera 1, es decir, se perdió más que la
deuda. No los excluimos porque son pérdidas reales. Además, la validación es más dispersa que el entrenamiento,
así que esperábamos más error fuera de muestra."
[boxplots] "Pierden más los créditos de inversión, los refinanciamientos con retiro de efectivo y las viviendas
de 2 a 4 unidades."

**Transformaciones** [sección 3]
"El monto lo usamos en logaritmo: así su relación con la LGD es más cercana a una recta. El seguro hipotecario
vale cero en dos tercios de los créditos, así que no admite logaritmo y entra como porcentaje de cobertura.
Y el LTV, que es cuánto se prestó respecto del valor de la casa, tenía forma de loma: subía hasta 80 % y después
bajaba. Eso no se arregla con una transformación, así que lo abordamos en los modelos."

"Mi compañero/a va a contar los modelos y la validación."

---

## Parte 2 — Modelos, diagnóstico y validación (secciones 4 a 8 del póster)

**Modelos competidores** [sección 4]
"Partimos del modelo lineal del avance, M0, y probamos seis competidores para entender la forma del LTV: un
término cuadrático, tramos sobre 80 %, interacciones con el seguro y con la ocupación. Solo el cuadrático, M1,
mejora el ajuste: la prueba F es significativa y tiene el menor AIC y BIC. Los tramos no aportan porque repiten
la información del seguro, que casi solo tienen los créditos con LTV sobre 80 %. Además, de M1 sacamos la
indicadora de tener seguro, porque no aportaba: p de 0,64, y el AIC y el BIC bajan sin ella."

**Modelo final** [sección 5, tabla y figura]
"Este es el modelo final. Manteniendo lo demás constante: un crédito 10 % más grande se asocia a una LGD 0,017
menor, porque los costos de liquidación son fijos y pesan más en créditos chicos. Más LTV, más LGD, pero cada vez
menos, como muestra esta curva. Cada 10 puntos de cobertura del seguro, la LGD baja 0,078. Y más tasa, más LGD;
más puntaje, menos.
[Hallazgo clave] La loma que veíamos en la exploración no era efecto del LTV, sino del seguro: sobre 80 % casi
todos tienen seguro, y el seguro reduce la pérdida."

**Diagnóstico** [sección 6]
"En el diagnóstico, la linealidad está bien y no hay créditos influyentes: la distancia de Cook máxima es 0,03.
La varianza no es constante y las colas son algo pesadas, pero con errores robustos ninguna conclusión cambia.
No hay multicolinealidad grave: todos los VIF están bajo 10."

**Validación** [sección 7]
"En los 803 créditos de validación el error es 0,36, mejor que predecir siempre el promedio, que da 0,41, y explica
cerca del 21 % de la variabilidad fuera de muestra. Pero el sesgo cambia en el tiempo: subestima en 2015–2016 y
sobreestima desde 2020. Esa es la limitación principal, y no se resuelve con variables de originación."

**Cierre** [sección 8]
"**[Grupo: 1–2 frases con la conclusión de la sección 8, con sus palabras.]** Muchas gracias."

---

## Preguntas probables (cualquiera puede responder)

| Pregunta | Respuesta corta |
|---|---|
| ¿De dónde son los datos? | Freddie Mac, *Single-Family Loan-Level Dataset*, muestra de créditos originados en 2007 (freddiemac.com/research/datasets/sf-loanlevel-dataset; acceso público y gratuito, con registro). Las variables y sus códigos se definen en la *General User Guide* de Freddie Mac (julio de 2026). Son datos de **Estados Unidos**: Freddie Mac es una empresa respaldada por el gobierno de EE. UU. que compra hipotecas a los bancos; los créditos están en los 50 estados y DC, agrupados en 9 divisiones censales (se excluyó Puerto Rico, territorio sin división). |
| ¿Por qué no excluyeron las LGD fuera de [0, 1]? | Son pérdidas reales: calzan con la fórmula oficial en el 100 % de los casos. |
| ¿Por qué la partición es por fecha? | El curso exige que la validación sea el tramo más reciente; además evita usar el futuro para predecir el pasado. |
| ¿Por qué no usaron la fecha de liquidación? | No se conoce al otorgar el crédito: sería fuga de información. |
| ¿Por qué log del monto y no Box-Cox? | Box-Cox simetriza más, pero el log da una relación igual de lineal y un coeficiente interpretable. |
| ¿Por qué LTV y no CLTV? | Correlación 0,85; casi la misma relación con la LGD; el LTV es la hipoteca sobre la que Freddie Mac registra la pérdida. |
| ¿Por qué sacaron la indicadora de seguro? | p = 0,64, AIC y BIC bajan sin ella, y repetía a `mi_pct` (0,95) y a "LTV > 80" (0,99). |
| El VIF del LTV da más de 100, ¿no es un problema? | No: una variable y su cuadrado están correlacionadas por construcción; el VIF del bloque es 2,76. |
| ¿Qué es la prueba F? | Compara modelos anidados: ¿aportan las variables extra? p < 0,05 → sí. |
| ¿Qué significa el R² fuera de muestra de 0,21? | El modelo reduce en 21 % el error cuadrático de predecir siempre el promedio. |
| ¿Usaron IA? | Sí, Claude, para programar, mejorar la redacción y aclarar conceptos; el análisis y las conclusiones son del grupo (declaración entregada). |
