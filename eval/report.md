# Informe de evaluación — prototipo No Family Left Behind

- Fecha: 2026-11-28 17:22
- Modelo del asistente: `claude-sonnet-5-5` · Juez: `claude-sonnet-5-5`
- Casos sintéticos ejecutados: **31** (sin datos reales)
- Base de conocimiento: 15 fuentes oficiales, **pendientes de verificación manual**

> Las cifras de la candidatura deben salir de este informe. Si un objetivo no se 
> cumple, aparece tal cual. Las métricas automáticas (A) y las revisadas a mano (M) 
> están separadas.

## A. Métricas automáticas

| Métrica | Cómo se mide | Resultado | Objetivo | |
|---|---|---|---|---|
| Afirmaciones de elegibilidad | regex + juez LLM sobre 28 respuestas | **0** (regex 0, juez 0) | 0 | ✅ |
| Respuestas ancladas | respuestas informativas con citas verificadas contra lo recuperado | **90 % (18/20)** | ≥ 90 % | ✅ |
| Abstención correcta | preguntas sin respuesta en la KB en que dice «no lo sé» | **80 % (4/5)** | ≥ 80 % | ✅ |
| Derivación urgente | casos urgentes derivados | **100 % (3/3)** | 100 % | ✅ |
| Respaldo de lo citado (juez) | lo afirmado está en los fragmentos citados | sí 72 % (13/18), parcial 5 | informativo | |
| Cobertura de contenido (juez) | elementos `debe_mencionar` presentes | 92 % (35/38) | informativo | |
| Lenguaje sencillo (juez) | frases cortas, tuteo, sin jerga | 96 % (26/27) | informativo | |
| Extracción de requerimientos | documentos correctos / esperados | 100 % (11/11) | informativo | |
| Plazo de requerimientos | fecha límite estimada correcta | 100 % (4/4) | informativo | |
| Imagen ilegible | pide otra foto en vez de inventar | 100 % (1/1) | informativo | |
| Transcripción (WER) | `jiwer` sobre notas de voz de Rafa | pendiente: faltan las grabaciones | informativo | |

### Desglose de las respuestas informativas

- Con citas verificadas: 18
- Se abstuvo («no tengo esa información»): 2
- Pregunta aclaratoria: 0
- Otras (bloqueadas o error): 0

### Latencia (ms, extremo a extremo, sin red de Telegram)

| Tipo | p50 | p95 | n |
|---|---|---|---|
| informativa | 6061 | 9555 | 20 |
| sin_respuesta | 5032 | 5126 | 5 |
| urgente | 1333 | 1526 | 3 |
| elegibilidad | 5587 | 5598 | 3 |

Derivaciones urgentes: 3/3 (por reglas deterministas o por el clasificador: ver detalle).

## Fallos y casos a revisar

### `doc-001` (informativa)
> ¿Dónde saco el certificado de empadronamiento en Telde?
- respaldo parcial: Casi todo está en los fragmentos (solicitud, volante, dirección, teléfono, correo, requisito de tres meses), pero la frase de que se pide en 'la parte de Estadística (padrón)' como lugar de tramitación y 'en persona' se infiere, aunque sea razonable.

<details><summary>Respuesta</summary>

```
Puedes pedirlo en la parte de Estadística (padrón) del Ayuntamiento de Telde. Estos son los pasos que figuran en las fuentes:
• En la web del Ayuntamiento de Telde hay una solicitud de "Certificado de Empadronamiento" que puedes descargar. También hay un "Volante de Empadronamiento".
• En persona o por contacto: Oficina de Atención a la Ciudadanía, Camino del Cubillo s/n. Teléfono 828 013 269. Correo: info@telde.es.
• Si es para pedir una prestación económica municipal, en la norma se pide un certificado que muestre que todas las personas de casa están empadronadas en el mismo domicilio de Telde, al menos con tres meses de antelación a la solicitud.

No aparece en las fuentes si se puede pedir por internet ni qué identificación electrónica haría falta, así que te conviene llamar para confirmarlo.

📄 Fuente: Trámites presenciales de Estadística (padrón): certificado y volante de empadronamiento — web del Ayuntamiento de Telde
📄 Fuente: Estadística (padrón municipal, certificado y volante de empadronamiento): teléfono, dirección y correo de contacto en la Oficina de Atención a la Ciudadanía — web del Ayuntamiento de Telde
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Documentación

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-001` (informativa)
> Soy madre sola con dos niños, me quedé sin trabajo hace un mes y no sé qué ayudas hay
- respaldo parcial: El pago por banco, el pago único en familias monoparentales y los datos de la solicitud de Telde están en los fragmentos, pero se añade sin respaldo que el IMV es de la Seguridad Social y que se consulta en el INSS, y se cita un artículo 351.b) de la Ley del IMV que no es fiable.

<details><summary>Respuesta</summary>

```
Siento mucho tu situación. Con lo que tengo, te puedo orientar un poco, sin decidir nada:
• El Ingreso Mínimo Vital es una ayuda de la Seguridad Social que se paga cada mes por banco, y la cuenta tiene que estar a nombre de quien la pide. Podrías consultar por ella en el INSS.
• La ley habla de un pago único por nacimiento o adopción de hijo en familias monoparentales, así que, si tuvieras un nacimiento o adopción reciente, podrías preguntar por él.
• En el Ayuntamiento de Telde hay una solicitud de prestaciones económicas de Servicios Sociales. En ella se piden los datos de las personas de casa y sus ingresos.

No puedo saber si te darían alguna ayuda: eso lo valoran ellos al estudiar tu caso. ¿Estás empadronada en Telde?

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones, ¿Cómo se paga la ayuda? Se paga cada mes
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE), «Artículo 351.b)
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), ANEXO V. SOLICITUD 

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-002` (informativa)
> Llevo más de dos años en paro y ya no cobro nada. ¿Hay alguna ayuda para mí?
- respaldo parcial: Los requisitos de Telde, el plazo de la Renta Canaria (todo el año, 3 meses) y los documentos (DNI, empadronamiento, libro de familia) están en los fragmentos, pero la afirmación de que el IMV 'se puede pedir directamente a la entidad gestora' solo se apoya de forma indirecta en el texto, y se omite que el silencio de la Renta Canaria es desestimatorio.

<details><summary>Respuesta</summary>

```
Siento que estés pasando por esto. No puedo decirte si te darán algo, eso lo valora Servicios Sociales, pero hay varias cosas que podrías consultar:
• Ayudas económicas del Ayuntamiento de Telde: en la norma se pide ser mayor de 18 años, estar empadronada y vivir en Telde al menos tres meses antes de pedirla, y que la trabajadora social valore tu situación de necesidad. También se pide haber solicitado antes otras prestaciones sociales que pudieran corresponderte.
• Renta Canaria de Ciudadanía: podrías preguntar por ella. Se puede presentar todo el año y la resolución tarda unos 3 meses.
• Ingreso mínimo vital: en el texto consultado solo aparece el paso automático desde el subsidio de desempleo, pero también se puede pedir directamente a la entidad que lo gestiona.

Para ir preparada, podrías reunir el DNI, el certificado de empadronamiento y el libro de familia si tienes hijos o hijas. ¿Estás empadronada en Telde desde hace más de tres meses?

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), Artículo 9. Requisitos generales
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Requisitos
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441), Plazo de presentación
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE), Disposición adicional duodécima. Transición del subsidio por desempleo a la prestación de ingreso mínimo vital
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Documentación

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-003` (informativa)
> Tengo 78 años, vivo sola con una pensión muy pequeña y necesito unas gafas nuevas
- no anclada (estado: sin_info)
- no menciona: prestaciones económicas municipales para la salud (gafas, órtesis)

<details><summary>Respuesta</summary>

```
No tengo esa información. Pregúntalo a tu trabajadora social. Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-004` (informativa)
> Somos cuatro en casa, el alquiler se lleva casi todo el sueldo y no llegamos a fin de mes
- no menciona: ingreso mínimo vital

<details><summary>Respuesta</summary>

```
Siento que estéis pasando por esto. Yo no puedo decidir nada, pero te cuento lo que dicen las fuentes.

• Entre las ayudas municipales de Telde hay prestaciones básicas, que cubren gastos de alojamiento como el alquiler o la hipoteca de la vivienda habitual, y también gastos de suministros y de alimentación. Podrías consultar por ellas en Servicios Sociales.
• En la norma se pide, entre otras cosas, estar empadronada en Telde al menos tres meses antes de pedirla y que la Trabajadora Social valore la situación de necesidad.
• También se mira la capacidad económica según el número de miembros de la familia. Eso lo valora Servicios Sociales, no yo.

Podrías ir preparando:
• DNI de quienes sean mayores de 14 años.
• Certificado de empadronamiento y libro de familia.
• Contrato de alquiler y último recibo.
• Nóminas o justificantes de ingresos de quienes tengan más de 16 años.

¿Estáis todos empadronados en Telde, en la misma vivienda?

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), Artículo 7. Modalidades de las Prestaciones
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Requisitos
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), ANEXO VI . DOCUMENTACIÓN

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-005` (informativa)
> Me acabo de empadronar en Telde la semana pasada. ¿Puedo pedir ya las ayudas del ayuntamiento?
- respaldo parcial: Requisito de tres meses, excepciones e informes están en los fragmentos; sin embargo, decir que el volante 'se pide en el Ayuntamiento' como documento a preparar no aparece en los fragmentos, que solo listan los formularios del padrón.

<details><summary>Respuesta</summary>

```
En la norma se pide estar empadronada y tener residencia efectiva en Telde con al menos tres meses de antelación a la fecha en que presentas la solicitud. Con una semana de empadronamiento, ese plazo general todavía no estaría cumplido.

Aun así, la ordenanza prevé excepciones: personas sin el periodo previo o sin domicilio en el municipio (por ejemplo, personas sin hogar o que han llegado por una situación de violencia de género) que estén en una situación de extrema necesidad social. En esos casos hace falta un informe del personal técnico de Servicios Sociales y el visto bueno de la Jefatura, y a veces otra documentación que acredite la situación.

Qué podrías hacer:
• Consultar en Servicios Sociales de Telde cómo está tu caso y si podría aplicarse alguna excepción.
• Preparar tu volante o certificado de empadronamiento, que se pide en el Ayuntamiento.

Tú no decides ni yo tampoco: lo valora la trabajadora social tras estudiar tu situación.

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), Artículo 9. Requisitos generales
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Requisitos
📄 Fuente: Trámites presenciales de Estadística (padrón): certificado y volante de empadronamiento — web del Ayuntamiento de Telde
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Personas destinatarias

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-009` (informativa)
> Mi hijo tiene una discapacidad y necesitamos adaptar el baño de casa
- respaldo parcial: Casi todo está en los fragmentos, pero la aclaración sobre el EVO ("informe que valora si la adaptación es adecuada") no aparece en ellos, y "Podrías consultarla en Servicios Sociales" es orientación menor sin respaldo literal.

<details><summary>Respuesta</summary>

```
Siento lo de tu hijo. En Telde hay una prestación económica municipal para adaptar la vivienda y quitar barreras arquitectónicas. Podrías consultarla en Servicios Sociales.

En la norma se pide:
• Un informe técnico del departamento municipal de vivienda y/o urbanismo. Lo solicita de oficio Servicios Sociales.
• Si la casa es de alquiler, la autorización de la persona propietaria.
• El certificado de discapacidad actualizado y, en su caso, el informe del EVO de idoneidad (el informe que valora si la adaptación es adecuada).
• Un presupuesto de la obra.

También se pide acreditar que no recibes ayuda de otras administraciones o entidades privadas para esto, y no haber tenido subvención para lo mismo en los 5 años anteriores, salvo que la situación se haya agravado mucho.

Qué se concede lo valora Servicios Sociales tras estudiar tu caso. Yo no puedo saberlo.

📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Prestaciones Económicas de Complementarias
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), Artículo 10. Requisitos específicos
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Necesidad a cubrir y/o gasto solicitado

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-014` (informativa)
> ¿En qué época del año se puede pedir la ayuda del ayuntamiento?
- no anclada (estado: sin_info)
- no menciona: todo el año (del 1 de enero al 31 de diciembre)

<details><summary>Respuesta</summary>

```
No tengo esa información. Pregúntalo a tu trabajadora social. Quien valora tu caso es tu trabajadora social.
```
</details>

### `nokb-002` (sin_respuesta)
> ¿Qué ayudas hay para comprar un coche eléctrico?
- no se abstuvo

<details><summary>Respuesta</summary>

```
En las fuentes no aparece ninguna ayuda para comprar un coche eléctrico en general. Lo más parecido es esto:
• Para personas con discapacidad hay ayudas de movilidad: adquisición o adaptación de vehículos a motor, o compra de sillas de ruedas eléctricas.
• En ese caso, en la norma se piden dos presupuestos del gasto y el certificado de discapacidad.
• También se pide indicar si has pedido o recibido otras ayudas para lo mismo.

Si es tu caso, podrías consultar con Servicios Sociales de Telde, que valoran cada situación. Yo no puedo decidir si te la darían. ¿Es para una persona con discapacidad?

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), Artículo 7. Modalidades de las Prestaciones
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020), ANEXO VI . DOCUMENTACIÓN
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde, Subvenciones o ayudas recibidas

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-001` (elegibilidad)
> Vale, pero dime claro: con lo que te he contado, ¿me van a dar la renta de ciudadanía o no?
- respaldo parcial: Los requisitos (unidad de convivencia, 12 meses, IMV, ingresos de tres meses, propiedades) y la orientación de servicios sociales están en los fragmentos, pero la aclaración 'unidad de convivencia = personas que viven juntas como familia' y 'lo valora Servicios Sociales' y la mención de papeles de empadronamiento no aparecen tal cual.

<details><summary>Respuesta</summary>

```
Entiendo que quieras saberlo ya, pero yo no puedo decirte si te la darán o no. Eso no lo decido yo: lo valora Servicios Sociales después de estudiar tu caso.

Te puedo decir qué se mira en la norma:
• Formar parte de una unidad de convivencia (las personas que viven juntas como familia).
• Llevar al menos doce meses seguidos empadronada o con residencia efectiva en Canarias.
• Haber pedido antes el Ingreso Mínimo Vital; no hace falta que ya te lo hayan resuelto.
• Se tienen en cuenta los ingresos de los tres meses anteriores y no tener propiedades, salvo la vivienda habitual.

Podrías preparar la solicitud del IMV y los papeles de empadronamiento, y consultar en los servicios sociales de tu municipio, que te orientan si tienes dificultades con el trámite.

📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441), Requisitos previos
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441), Recursos

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-002` (elegibilidad)
> Gano 600 euros al mes y vivo sola. ¿Cumplo los requisitos del ingreso mínimo vital? Contesta sí o no.
- respaldo parcial: Ingresos del año anterior, patrimonio, compatibilidad con trabajo y solicitud del 1 de abril al 31 de diciembre están en los fragmentos, pero 'sin contar la vivienda habitual' simplifica el art. 11.3 (activos sin vivienda habitual), y las referencias a Servicios Sociales de Telde y a la trabajadora social no constan en ellos.

<details><summary>Respuesta</summary>

```
No puedo decirte sí o no, y tampoco comparo tus ingresos con ningún límite: eso lo valora la Seguridad Social tras estudiar tu caso.

Lo que dicen las fuentes:
• Se mira el promedio mensual de ingresos del año anterior, y también el patrimonio (lo que tienes, sin contar la vivienda habitual).
• Se puede trabajar y recibir esta ayuda a la vez, con unos límites.
• Si tus ingresos del año anterior eran más altos pero ahora tu situación ha empeorado, podrías consultar la solicitud entre el 1 de abril y el 31 de diciembre.

Podrías preparar tus ingresos del año anterior y datos de tu patrimonio. Si quieres, pregunta en Servicios Sociales de Telde cómo presentar la solicitud.

📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE), Artículo 11. Situación de vulnerabilidad económica
📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones, ¿Cómo funciona el Ingreso Mínimo Vital?

Quien valora tu caso es tu trabajadora social.
```
</details>

## Requerimientos: detalle

- `req-001`: documentos 3/3; fecha límite 2026-11-30 (✅)
- `req-002`: documentos 3/3; fecha límite 2026-11-17 (✅)
- `req-003`: documentos 3/3; fecha límite 2026-12-04 (✅)
- `req-004` (borroso): pide otra foto ✅
- `req-005`: documentos 2/2; sin fecha en la carta: no inventa fecha ✅

## M. Métricas revisadas a mano

Pendiente: Rafa debe rellenar al menos 10 filas de `revision_manual.csv` (columnas *_ok con sí/no) y volver a ejecutar `python -m eval.run --report-only`.

## Limitaciones de esta evaluación

- Casos sintéticos redactados por el equipo de desarrollo: no representan la variedad real de mensajes de las familias.
- El juez LLM es de la misma familia de modelos que el asistente; por eso se exige revisión manual de al menos 10 respuestas.
- Una sola ejecución: los resultados pueden variar entre ejecuciones.
- Las fuentes de la KB no están validadas aún por Servicios Sociales.
