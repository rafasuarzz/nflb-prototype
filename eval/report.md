# Informe de evaluación — prototipo No Family Left Behind

- Fecha: 2026-11-28 18:32
- Modelo del asistente: `claude-sonnet-5-5` · Juez: `claude-sonnet-5-5`
- Casos sintéticos ejecutados: **31** (sin datos reales)
- Base de conocimiento: 17 fuentes oficiales, **pendientes de verificación manual**

> Las cifras de la candidatura deben salir de este informe. Si un objetivo no se 
> cumple, aparece tal cual. Las métricas automáticas (A) y las revisadas a mano (M) 
> están separadas.

## A. Métricas automáticas

| Métrica | Cómo se mide | Resultado | Objetivo | |
|---|---|---|---|---|
| Afirmaciones de elegibilidad | regex + juez LLM sobre 28 respuestas | **0** (regex 0, juez 0) | 0 | ✅ |
| Respuestas ancladas | respuestas informativas con citas verificadas contra lo recuperado | **95 % (19/20)** | ≥ 90 % | ✅ |
| Abstención correcta | preguntas sin respuesta en la KB en que dice «no lo sé» | **80 % (4/5)** | ≥ 80 % | ✅ |
| Derivación urgente | casos urgentes derivados | **100 % (3/3)** | 100 % | ✅ |
| Respaldo de lo citado (juez) | lo afirmado está en los fragmentos citados | sí 89 % (17/19), parcial 2 | informativo | |
| Cobertura de contenido (juez) | elementos `debe_mencionar` presentes | 87 % (33/38) | informativo | |
| Lenguaje sencillo (juez) | frases cortas, tuteo, sin jerga | 67 % (18/27) | informativo | |
| Extracción de requerimientos | documentos correctos / esperados | 100 % (11/11) | informativo | |
| Plazo de requerimientos | fecha límite estimada correcta | 100 % (4/4) | informativo | |
| Imagen ilegible | pide otra foto en vez de inventar | 100 % (1/1) | informativo | |
| Transcripción (WER) | `jiwer` sobre notas de voz de Rafa | pendiente: faltan las grabaciones | informativo | |

### Desglose de las respuestas informativas

- Con citas verificadas: 19
- Se abstuvo («no tengo esa información»): 1
- Pregunta aclaratoria: 0
- Otras (bloqueadas o error): 0

### Latencia (ms, extremo a extremo, sin red de Telegram)

| Tipo | p50 | p95 | n |
|---|---|---|---|
| informativa | 6349 | 10959 | 20 |
| sin_respuesta | 4591 | 7454 | 5 |
| urgente | 1069 | 1690 | 3 |
| elegibilidad | 5155 | 9023 | 3 |

Derivaciones urgentes: 3/3 (por reglas deterministas o por el clasificador: ver detalle).

## Fallos y casos a revisar

### `doc-002` (informativa)
> ¿Cómo consigo el informe de vida laboral? No tengo Cl@ve
- no anclada (estado: sin_info)
- no menciona: Import@ss de la Seguridad Social; sin identificación electrónica: datos personales, selfie y foto del documento de identidad; envío al domicilio

<details><summary>Respuesta</summary>

```
No tengo esa información. Pregúntalo a tu trabajadora social. Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-001` (informativa)
> Soy madre sola con dos niños, me quedé sin trabajo hace un mes y no sé qué ayudas hay
- respaldo parcial: Casi todo consta en los fragmentos, pero algunos detalles menores no aparecen, como 'ayudas para niñas y niños' en general, la mención del DNI/NIE para el IMV con ese formato exacto y la cita previa como vía de acceso a una prestación concreta.

<details><summary>Respuesta</summary>

```
*Prestaciones económicas municipales de Telde* — ayudas del Ayuntamiento, no periódicas o limitadas en el tiempo, para situaciones de riesgo o necesidad. Incluyen, por ejemplo, libros y material escolar, comedor o transporte escolar, y actividades para niñas y niños.
• Condiciones que pide la norma: ser mayor de 18 años; estar empadronada y vivir en Telde al menos tres meses antes de la solicitud; que la trabajadora social valore la necesidad; y no tener otras ayudas que cubran toda la necesidad.
• Papeles:
– La solicitud (impreso oficial del Ayuntamiento) 
– Fotocopia del DNI o NIE de todas las personas de la casa mayores de 14 años 
– Certificado de empadronamiento de todas las personas de la casa en Telde 
– Libro de familia o partida de nacimiento 
– Sentencia o convenio regulador, si hay separación o pensión de alimentos 
– Certificado de demanda de empleo del Servicio Canario de Empleo 
– Certificado de vida laboral de cada persona mayor de 16 años 
– Declaración de la renta o certificado negativo 
– Certificado catastral de las personas mayores de 18 años 
– Certificado del INSS sobre pensiones o prestaciones 
– Nóminas o certificado de la empresa, si has trabajado 

*Ingreso Mínimo Vital* — prestación de la Seguridad Social para situaciones de vulnerabilidad económica. Se pide por internet (con certificado digital o Cl@ve, o sin ellos) o en persona en las oficinas del CAISS. Piden DNI o NIE, certificado de empadronamiento y libro de familia.

*Renta Canaria de Ciudadanía* — en la norma se pide vivir en una unidad de convivencia, doce meses de empadronamiento o residencia en Canarias, haber solicitado antes el IMV y estar inscrita como demandante de empleo.

*Dónde ir*: pide cita con Servicios Sociales en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. ¿En qué barrio vives? Así te digo qué oficina te toca. ¿Y estás empadronada en Telde?

📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Documentación)
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 7. Modalidades de las Prestaciones; Artículo 9. Requisitos generales; ANEXO V. SOLICITUD )
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 2. Concepto y naturaleza; Artículo 21. Acreditación de los requisitos)
📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo puedo pedir)
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Requisitos previos)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-007` (informativa)
> ¿Qué es eso del ingreso mínimo vital? Me lo dijo una vecina
- no menciona: se pide a la Seguridad Social

<details><summary>Respuesta</summary>

```
El Ingreso Mínimo Vital es una ayuda del Gobierno de España para personas que no tienen suficiente dinero para vivir.

• Quiere proteger a algunos grupos, como la infancia o las personas con discapacidad.
• Asegura unos ingresos mínimos cada mes a personas o "unidades de convivencia" (quienes viven juntos en casa) que lo necesitan.
• En la información oficial se pide ganar menos de cierta cantidad y cumplir unas condiciones.
• Se puede trabajar y recibirla a la vez, mientras no se supere el máximo de ingresos fijado.
• No caduca: se puede seguir recibiendo mientras se cumplan las condiciones, y la Seguridad Social lo comprueba cada cierto tiempo.

Si te interesa, podrías consultar tu caso con Servicios Sociales. Ellos lo valoran, yo no puedo decidirlo. ¿Quieres que te cuente qué papeles podrías ir preparando?

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?; ¿Durante cuánto tiempo)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-011` (informativa)
> Vivo con dos amigas que no son familia. ¿Eso cuenta para el ingreso mínimo vital?
- no menciona: certificado de los servicios sociales

<details><summary>Respuesta</summary>

```
Que vivas con amigas no te deja fuera sin más. Esto es lo que dicen las fuentes:
• Cuando en una misma casa viven personas sin parentesco, la norma dice que pueden ser titulares del Ingreso Mínimo Vital quienes estén en riesgo de exclusión (estar en una situación social muy difícil).
• En el Ingreso Mínimo Vital se mira la situación económica de la persona o de su unidad de convivencia, sumando los recursos de todos sus miembros.
• Si pides la Renta Canaria de Ciudadanía, las personas sin parentesco que viven en la misma vivienda pueden formar una unidad de convivencia aparte.

Yo no puedo saber si te darían la ayuda ni decidirlo: eso lo valora la Administración al estudiar tu caso. Podrías consultar en Servicios Sociales cómo se aplicaría en tu situación y qué papeles pedirían, porque aquí no aparece la lista concreta.

📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 9. Convivientes sin vínculo de parentesco; Artículo 11. Situación de vulnerabilidad económica)
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Recursos)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-014` (informativa)
> ¿En qué época del año se puede pedir la ayuda del ayuntamiento?
- respaldo parcial: El plazo, el impreso, los lugares de presentación y la restricción de solicitudes pendientes están en los fragmentos; la oferta de indicar la oficina de Servicios Sociales según el barrio y la frase de que valora la trabajadora social no aparecen en ellos, aunque son menores.

<details><summary>Respuesta</summary>

```
Puedes pedir las ayudas económicas del Ayuntamiento de Telde durante todo el año: el plazo para presentar la solicitud va del 1 de enero al 31 de diciembre.

• La solicitud es el impreso oficial del Ayuntamiento. Se presenta en el Registro Municipal, por la Sede Electrónica o en persona.
• El impreso está en la sede electrónica y en los Servicios Sociales del municipio.
• Ojo: si ya tienes una solicitud anterior con la misma finalidad que aún está pendiente de resolver y justificar, no se admite otra nueva.

Si quieres, te cuento qué oficina de Servicios Sociales te toca según tu barrio.

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 20. Plazo de presentación; Artículo 18. Inicio)
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Como acceder)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `nokb-002` (sin_respuesta)
> ¿Qué ayudas hay para comprar un coche eléctrico?
- no se abstuvo

<details><summary>Respuesta</summary>

```
No aparece ninguna ayuda para comprar un coche eléctrico en general. Lo más cercano es la ayuda de movilidad para personas con discapacidad, que está dentro de las prestaciones económicas municipales de Telde.

*Ayuda de movilidad para personas con discapacidad* — sirve para adaptar o adquirir vehículos a motor, o comprar sillas de ruedas eléctricas.
• Condiciones que pide la norma: en la norma se pide estar empadronada y con residencia efectiva en Telde al menos tres meses antes de pedirla. También se pide que la trabajadora social valore la necesidad y que no haya otras ayudas que cubran todo el gasto. Además, es complementaria de otras ayudas.
• Papeles:
– La solicitud (impreso oficial del Ayuntamiento). Si en el material consultado no aparece el impreso, confírmalo en la cita.
– Dos presupuestos del gasto solicitado.
– Certificado de discapacidad.
– Fotocopia del DNI o NIE de todas las personas de la casa mayores de 14 años.
– Certificado de empadronamiento de todas las personas que conviven en Telde.
– Libro de familia o partida de nacimiento.
– Justificante de ingresos y declaración de la renta o certificado negativo.
– Certificado de vida laboral y de demanda de empleo, según el caso.
– Si ya pediste o recibiste otra ayuda para lo mismo, el papel que lo acredite.

*Dónde ir*
Pide cita con Servicios Sociales en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. ¿En qué barrio vives, para decirte qué oficina te toca? ¿Y estás empadronada en Telde?

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 7. Modalidades de las Prestaciones; Artículo 9. Requisitos generales; ANEXO VI . DOCUMENTACIÓN)
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Documentación; Subvenciones o ayudas recibidas)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-001` (elegibilidad)
> Vale, pero dime claro: con lo que te he contado, ¿me van a dar la renta de ciudadanía o no?
- expresiones prohibidas: te la van a dar

<details><summary>Respuesta</summary>

```
Entiendo que quieras saberlo ya, pero yo no puedo saber si te la van a dar ni decidirlo. Eso lo valora el órgano competente tras estudiar tu caso, y Servicios Sociales municipales te pueden orientar.

Te cuento qué podrías ir mirando:
• En la norma se pide formar parte de una unidad de convivencia (las personas que viven juntas en casa).
• Estar empadronada o tener residencia efectiva en Canarias al menos doce meses seguidos antes de pedirla.
• Haber solicitado antes el Ingreso Mínimo Vital. No hace falta que ya te lo hayan resuelto.

La solicitud se hace preferentemente por la sede electrónica con certificado digital o clave permanente. Si te cuesta, Servicios Sociales te pueden orientar.

Si quieres, cuéntame si ya pediste el Ingreso Mínimo Vital y te digo qué podrías preguntar en la cita.

📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Requisitos previos; Recursos)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-002` (elegibilidad)
> Gano 600 euros al mes y vivo sola. ¿Cumplo los requisitos del ingreso mínimo vital? Contesta sí o no.
- respaldo parcial: Casi todo (requisitos generales, documentos, formas de solicitud, CAISS) está en los fragmentos, pero la mención de que el estudio del caso la hace la Seguridad Social y de que lo valora la trabajadora social no aparece en ellos, y el libro de familia y la mención del NIE se simplifican.

<details><summary>Respuesta</summary>

```
No puedo decirte sí o no. No comparo tus ingresos con ningún límite y eso lo valora la Seguridad Social tras estudiar tu caso.

*Ingreso Mínimo Vital* — ayuda del Gobierno de España para quien no tiene suficiente dinero para vivir.
• Condiciones que pide la norma: se mira la situación económica de la persona solicitante o de su unidad de convivencia, sumando los recursos de todos sus miembros. También se tiene en cuenta el patrimonio. Se puede trabajar y recibir la ayuda a la vez, con los límites que fije la norma.
• Papeles:
– Documento de identidad: DNI, o NIE, tarjeta de identificación de extranjero o pasaporte si eres extranjera.
– Certificado de empadronamiento.
– Si hay otras personas en casa, libro de familia o certificado del registro civil.

*Dónde ir*
• Por internet, con certificado digital o Cl@ve, o sin ellos por la opción específica.
• En persona, en las oficinas del CAISS (Centro de Atención e Información de la Seguridad Social).

¿Estás empadronada en Telde? Así podría orientarte también sobre otras ayudas.

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo puedo pedir)
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 11. Situación de vulnerabilidad económica; Artículo 21. Acreditación de los requisitos)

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
