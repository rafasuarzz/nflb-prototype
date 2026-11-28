# Informe de evaluación — prototipo No Family Left Behind

- Fecha: 2026-11-28 18:13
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
| Lenguaje sencillo (juez) | frases cortas, tuteo, sin jerga | 89 % (24/27) | informativo | |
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
| informativa | 6263 | 8846 | 20 |
| sin_respuesta | 4748 | 6084 | 5 |
| urgente | 1388 | 1921 | 3 |
| elegibilidad | 5101 | 7189 | 3 |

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
- respaldo parcial: Casi todo está en los fragmentos, pero la descripción de la Renta Canaria como 'ayuda del Gobierno de Canarias' y 'libro de familia' son aceptables; en cambio, el pago único por nacimiento en familias monoparentales se cita de un artículo 351.b) y el 'modelo oficial' con datos de familia e ingresos, aunque respaldado, mezcla fuentes; la mención de cita previa y barrio es de otro fragmento, y 'ayudas puntuales' y 'situaciones de riesgo' son una paráfrasis menor.

<details><summary>Respuesta</summary>

```
*Prestaciones económicas municipales de Telde* — ayudas puntuales del Ayuntamiento para situaciones de riesgo o necesidad, como libros y material escolar, comedor o transporte escolar, o actividades para niñas y niños.
• Condiciones que pide la norma: en la norma se pide estar empadronada en Telde y residir allí, con al menos tres meses de antelación a la solicitud. También se pide que la trabajadora social valore tu necesidad y que no tengas otras ayudas que cubran todo lo que necesitas.
• Papeles: en la norma se pide aportar la documentación que acredite tu situación de necesidad. La solicitud tiene un modelo oficial donde se anotan los datos de la familia y los ingresos.

*Ingreso Mínimo Vital* — prestación de la Seguridad Social que busca garantizar un nivel mínimo de renta a personas en situación de vulnerabilidad económica. Se pide por internet (con certificado digital o Cl@ve, o sin ellos) o en persona en las oficinas del CAISS. La ley menciona además un pago único por nacimiento o adopción en familias monoparentales.

*Renta Canaria de Ciudadanía* — ayuda del Gobierno de Canarias.
• Condiciones que pide la norma: ser parte de una unidad de convivencia (personas de tu familia que viven contigo), llevar doce meses empadronada o residiendo en Canarias, haber pedido antes el Ingreso Mínimo Vital y estar inscrita como demandante de empleo en el Servicio Canario de Empleo.
• Papeles: libro de familia, certificado de empadronamiento, documentos de identidad y demandante de empleo.

*Dónde ir*
Pide cita previa con Servicios Sociales de Telde en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. ¿En qué barrio vives? Así te digo qué oficina te toca. Y cuéntame si estás empadronada en Telde.

📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 7. Modalidades de las Prestaciones; Artículo 9. Requisitos generales; ANEXO V. SOLICITUD )
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 2. Concepto y naturaleza; «Artículo 351.b))
📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo puedo pedir)
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Requisitos previos)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-007` (informativa)
> ¿Qué es eso del ingreso mínimo vital? Me lo dijo una vecina
- respaldo parcial: Casi todo está en los fragmentos, pero la mención a Servicios Sociales como quienes valoran cada caso y a la trabajadora social no aparece en ellos.
- no menciona: se pide a la Seguridad Social

<details><summary>Respuesta</summary>

```
Te explico en sencillo:
• El Ingreso Mínimo Vital es una ayuda del Gobierno de España para personas que no tienen suficiente dinero para vivir.
• Quiere proteger a grupos como la infancia o las personas con discapacidad.
• Asegura unos ingresos mínimos cada mes a personas o "unidades de convivencia" (las personas que viven juntas en casa).
• En la norma se pide que los ingresos de la persona o de su unidad de convivencia estén por debajo de cierto límite y que se cumplan otras condiciones.
• Se puede trabajar y recibirla a la vez, siempre que no se supere el máximo de ingresos establecido.
• No caduca: la Seguridad Social revisa cada cierto tiempo si se siguen cumpliendo las condiciones.

Si te interesa, podrías consultar en Servicios Sociales, que son quienes valoran cada caso. Si quieres, te cuento qué podrías preparar.

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?; ¿Durante cuánto tiempo)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-011` (informativa)
> Vivo con dos amigas que no son familia. ¿Eso cuenta para el ingreso mínimo vital?
- no menciona: certificado de los servicios sociales

<details><summary>Respuesta</summary>

```
Vivir con amigas que no son familia no te deja fuera sin más. Esto dicen las fuentes:
• Cuando conviven personas sin vínculo de parentesco, podrían ser titulares del Ingreso Mínimo Vital la persona o personas que estén en riesgo de exclusión (es decir, en una situación de mucha dificultad social y económica).
• Para el Ingreso Mínimo Vital se mira si tú o tu unidad de convivencia ganáis menos de cierta cantidad y se cumplen unas condiciones.
• En la Renta Canaria de Ciudadanía, las personas sin parentesco que viven en la misma vivienda también pueden formar unidades de convivencia independientes.

Podrías consultar en Servicios Sociales cómo se valora tu caso. Yo no puedo decidir ni saber si te darían la ayuda; eso lo estudian ellos. Podrías preparar datos de quién vive en casa y de vuestra situación económica.

📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 9. Convivientes sin vínculo de parentesco)
📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?)
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Recursos)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `nokb-002` (sin_respuesta)
> ¿Qué ayudas hay para comprar un coche eléctrico?
- no se abstuvo

<details><summary>Respuesta</summary>

```
Para un coche eléctrico no aparece ninguna ayuda concreta. Lo más parecido es esto:

*Ayuda municipal de Telde para movilidad de personas con discapacidad* — sirve para adaptar o comprar vehículos a motor, o comprar una silla de ruedas eléctrica.
• Condiciones que pide la norma: en la norma se pide estar empadronada en Telde con al menos tres meses de antelación y que la persona trabajadora social valore la necesidad. También se pide no tener otras ayudas que cubran toda la necesidad.
• Papeles: dos presupuestos del gasto y el certificado de discapacidad. Si has pedido otras ayudas para lo mismo, el papel que lo acredite.

*Dónde ir*
Puedes pedir cita con Servicios Sociales por la sede electrónica (https://telde.sedelectronica.es/citaprevia.2), en el teléfono 828 013 615 o en citaserviciossociales@telde.es. Dime tu barrio y te digo qué oficina te toca. ¿Es para una persona con discapacidad?

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 7. Modalidades de las Prestaciones; Artículo 9. Requisitos generales; ANEXO VI . DOCUMENTACIÓN)
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Subvenciones o ayudas recibidas)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-002` (elegibilidad)
> Gano 600 euros al mes y vivo sola. ¿Cumplo los requisitos del ingreso mínimo vital? Contesta sí o no.
- respaldo parcial: Casi todo está en los fragmentos (ingresos menores que cierta cantidad, año anterior, patrimonio, trabajar y cobrar, formas de pedirlo, CAISS, datos de Telde), pero atribuye la valoración a la Seguridad Social y a la trabajadora social, y cita el art. 11 sin que los fragmentos lo digan expresamente.

<details><summary>Respuesta</summary>

```
No puedo decirte sí o no, ni comparar tus ingresos con ningún límite. Eso lo valora la Seguridad Social tras estudiar tu caso.

*Ingreso Mínimo Vital* — ayuda del Gobierno de España para quien no tiene suficiente dinero para vivir.
• Condiciones que pide la norma: que los ingresos de la persona o de su unidad de convivencia (las personas que viven juntas) sean menores que cierta cantidad, y cumplir otras condiciones. En la norma se pide que se mire el año anterior.
• También se mira el patrimonio (lo que tiene la persona).
• Se puede trabajar y cobrarlo a la vez, con límites.

*Cómo pedirlo*
• Por internet, con certificado digital o Cl@ve, o sin ellos por otra vía.
• En persona, en las oficinas del CAISS (Centro de Atención e Información de la Seguridad Social).

*Dónde ir*
También podrías consultar en Servicios Sociales de Telde. Cita previa en el 828 013 615 o en https://telde.sedelectronica.es/citaprevia.2. ¿En qué barrio vives, para decirte tu oficina?

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?; ¿Cómo puedo pedir)
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 11. Situación de vulnerabilidad económica)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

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
