# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. (David Amanta) · **De:** Equipo de Business Intelligence · **Fecha:** 16/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto forman dos grupos: los laborables, con mediana de USD 1 573,5, y los fines de semana, con mediana de USD 2 470,5.
La diferencia es de USD 897 (57 % más en fin de semana) y explica los dos picos del histograma general.
Antes de escalar el formato, gerencia debe planificar ambos tipos de día por separado y verificar los días extremos, desde USD 320 hasta USD 3 781.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Samborondón, Cumbayá, El Inca y El Batán) |
| Días por tienda | 30 |
| Días laborables | 80 registros (20 por tienda) |
| Días de fin de semana | 40 registros (10 por tienda) |
| Valores faltantes | 0 |

Todas las tiendas cubren las mismas fechas y la misma mezcla de laborables y fines de semana. Por eso sus medianas y su dispersión se pueden comparar sin que una tienda se beneficie de tener más días de alta venta.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2 115,3 | 1 858,0 | 547,5 | 1 566 | 3 781 |
| Cumbayá | 30 | 1 999,3 | 1 780,0 | 456,5 | 1 445 | 2 738 |
| El Inca | 30 | 1 789,0 | 1 589,5 | 440,4 | 1 274 | 2 558 |
| El Batán | 30 | 1 569,7 | 1 482,0 | 503,4 | 320 | 2 472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1 583,1 | 1 573,5 | 242,7 | 1 025 | 2 534 |
| Fin de semana | 40 | 2 438,8 | 2 470,5 | 473,3 | 320 | 3 781 |
| **Todos** | 120 | 1 868,3 | 1 731,5 | 525,9 | 320 | 3 781 |

Samborondón tiene la mediana más alta (USD 1 858) y El Batán la más baja (USD 1 482). Las medianas de laborable y fin de semana se separan USD 897.
La mediana es más estable ante los atípicos porque depende del orden de los datos y no de la magnitud de los extremos.

## 3. Gráfico de puntos

### Puntos por tienda

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

Las medianas descienden de Samborondón (USD 1 858) a El Batán (USD 1 482), y cada tienda muestra dos concentraciones de puntos.
Se separan del resto los USD 3 781 y 3 377 de Samborondón y los USD 320 de El Batán.

### Puntos por tipo de día

![Ventas diarias por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

El color explica las dos concentraciones: los laborables quedan casi siempre por debajo de USD 2 000 y los fines de semana por encima de USD 1 900.
Las excepciones claras son un laborable de Cumbayá (USD 2 534) y un domingo de El Batán (USD 320).

## 4. Histogramas y elección de intervalos

![Histograma con 10 intervalos](figuras/hist_bins10.png)

![Histograma con 20 intervalos](figuras/hist_bins20.png)

![Histograma con 40 intervalos](figuras/hist_bins40.png)

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Dos picos: 42 días entre USD 1 358 y 1 704, y 25 entre USD 2 397 y 2 743. | Intervalos anchos (USD 346) que ocultan detalle y suavizan el valle. |
| 20 | Dos picos (26 y 15 días), un valle de 4 días entre USD 2 050 y 2 224 y tres valores aislados. | Sigue mezclando laborables y fines de semana. |
| 40 | Se mantienen las dos zonas, con mucho más detalle (intervalos de USD 87). | Forma irregular: pasa de 9 a 1 y a 15 días en intervalos contiguos. |

**Bins elegidos:** 20 · **Justificación con conteos:** muestran con claridad el pico laborable (26 días entre USD 1 531 y 1 704), el de fin de semana (15 días entre USD 2 397 y 2 570) y el valle entre ambos (4 días), sin el ruido de 40 intervalos.

La media (USD 1 868) está a la derecha de la mediana (USD 1 732), con una diferencia de USD 137.
La mediana cae en la zona de los laborables, que son dos tercios de los datos, mientras que las ventas altas de fin de semana elevan la media.

## 5. Histograma por tipo de día

![Histograma por tipo de día](figuras/hist_por_tipo_dia.png)

Los laborables tienen un solo pico, casi simétrico, con mediana de USD 1 573,5 y un valor aislado de USD 2 534.
Los fines de semana también tienen un pico principal, en torno a USD 2 470,5, con más dispersión y extremos en ambos lados (USD 320, 3 377 y 3 781).
La forma bimodal del histograma general no es propia de cada día: resulta de mezclar dos grupos con niveles de venta distintos.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 15/11/2026 | Domingo | El Batán | Fin de semana | 320 | Mínimo. Posible cierre parcial o corte de servicio: solo 8 clientes. |
| 21/11/2026 | Sábado | Samborondón | Fin de semana | 3 781 | Máximo. Posible promoción, aniversario o evento local: 103 clientes. |
| 06/11/2026 | Viernes | Cumbayá | Laborable | 2 534 | Laborable más alto. Posible promoción o compra extraordinaria: 62 clientes. |
| 01/11/2026 | Domingo | Samborondón | Fin de semana | 3 377 | Posible mayor afluencia por el feriado largo de Difuntos e Independencia de Cuenca: 94 clientes. |

Estas causas son hipótesis: deben confirmarse con la bitácora de cada tienda, el calendario de promociones y el registro de caja.

Los USD 2 534 parecen normales en el total, porque son una venta habitual de fin de semana. Dentro de los laborables son atípicos: superan en USD 569 al siguiente valor más alto (USD 1 965).

**Nota sobre el calendario:** los datos marcan como laborables el 2, 3 y 20 de noviembre, que según la prensa ecuatoriana fueron días de descanso. Sus ventas se parecen a las de un laborable, pero conviene confirmar esa clasificación.

## 7. Interpretación para gerencia

Un día típico vende cerca de USD 1 574 entre semana y USD 2 470 en fin de semana, por lo que personal e inventario deben planificarse con dos niveles.
Los días del 01/11, 06/11, 15/11 y 21/11 se salen del patrón y deben investigarse antes de usarlos en proyecciones.
Antes de escalar, conviene registrar promociones, cierres y feriados, y ampliar la observación, ya que 30 días no permiten evaluar estacionalidad.

