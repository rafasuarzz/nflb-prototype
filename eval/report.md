# Informe de evaluación — prototipo No Family Left Behind

- Fecha: 2026-11-28 18:40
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
| Respaldo de lo citado (juez) | lo afirmado está en los fragmentos citados | sí 84 % (16/19), parcial 3 | informativo | |
| Cobertura de contenido (juez) | elementos `debe_mencionar` presentes | 87 % (33/38) | informativo | |
| Lenguaje sencillo (juez) | frases cortas, tuteo, sin jerga | 93 % (25/27) | informativo | |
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
| informativa | 6319 | 11729 | 20 |
| sin_respuesta | 4874 | 6943 | 5 |
| urgente | 1259 | 1574 | 3 |
| elegibilidad | 5229 | 6780 | 3 |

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
- respaldo parcial: Casi todo está en los fragmentos, pero 'o actividades para niños y niñas', la unidad de convivencia con 'madre o padre e hijos menores' y la frase sobre el IMV como ayuda para vulnerabilidad están respaldadas; en cambio la lista de papeles mezcla requisitos que la norma pide solo 'en los casos que proceda' y no aclara que algunos aplican a todos los miembros mayores de 16 años, además de omitir condiciones menores.

<details><summary>Respuesta</summary>

```
*Prestaciones económicas municipales de Telde* — ayudas del Ayuntamiento para situaciones de riesgo o necesidad, que no son periódicas o duran un tiempo limitado.
• Condiciones que pide la norma: en la norma se pide estar empadronada y vivir en Telde al menos tres meses antes de pedirla; que la trabajadora social valore tu necesidad; y no tener otras ayudas que cubran toda esa necesidad. También cubren cosas como libros y material escolar, o actividades para niños y niñas.
• Papeles:
– La solicitud (impreso oficial del Ayuntamiento) 
– Fotocopia del DNI o documento que lo sustituya, de las personas de la casa mayores de 14 años 
– Certificado de empadronamiento colectivo (papel del Ayuntamiento con todas las personas apuntadas en tu casa) 
– Libro de familia (librito del Registro Civil con los datos de la pareja y de los hijos) o partida de nacimiento 
– Si hay pensión de alimentos: sentencia o convenio regulador (acuerdo aprobado por el juzgado) 
– Si pagas alquiler: contrato y último recibo 
– Últimas nóminas o certificado de la empresa, si has trabajado 
– Certificado del INSS de pensiones o prestaciones 
– Declaración de la renta o certificado negativo 
– Certificado catastral (papel del Catastro que dice si tienes casas, pisos o terrenos) de los mayores de 18 años 
– Certificado de demanda de empleo (papel del Servicio Canario de Empleo que dice que estás apuntada como persona que busca trabajo) 
– Vida laboral (papel de la Seguridad Social con tus trabajos) 
– Alta de Tercero (impreso con tu cuenta del banco para que el Ayuntamiento pueda pagarte) 

*Renta Canaria de Ciudadanía* — ayuda del Gobierno de Canarias.
• En la norma se pide formar una unidad de convivencia, llevar doce meses empadronada o residiendo en Canarias, haber pedido antes el Ingreso Mínimo Vital y estar apuntada como demandante de empleo.
• La unidad de convivencia incluye a la madre o el padre y sus hijos e hijas menores.

*Ingreso Mínimo Vital* — prestación de la Seguridad Social para quien está en vulnerabilidad económica. Se pide por internet con Cl@ve o certificado digital, o en persona en las oficinas del CAISS.

*Dónde ir*
Pide cita con Servicios Sociales en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. ¿En qué barrio vives, para decirte qué oficina te toca? ¿Y estás empadronada en Telde?

📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Documentación)
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 9. Requisitos generales; Artículo 7. Modalidades de las Prestaciones; ANEXO V. SOLICITUD )
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Requisitos previos)
📄 Fuente: Ley 5/2022, de 19 de diciembre, de la Renta Canaria de Ciudadanía (texto consolidado, BOE) (Artículo 7. Unidad de convivencia)
📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 2. Concepto y naturaleza)
📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo puedo pedir)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-007` (informativa)
> ¿Qué es eso del ingreso mínimo vital? Me lo dijo una vecina
- no menciona: se pide a la Seguridad Social

<details><summary>Respuesta</summary>

```
El Ingreso Mínimo Vital es una ayuda del Gobierno de España para las personas que no tienen suficiente dinero para vivir.

• Quiere proteger a grupos como la infancia o las personas con discapacidad.
• Asegura unos ingresos mínimos cada mes a personas o a unidades de convivencia (las personas que viven juntas en casa) que lo necesitan.
• En la norma se pide ganar menos de cierta cantidad y cumplir unas condiciones. La cantidad cambia según el tipo de unidad de convivencia y lo ganado al año.
• Se puede trabajar y recibirlo a la vez, mientras no se supere el máximo de ingresos establecido.
• No caduca: se mantiene mientras se cumplan las condiciones, y la Seguridad Social lo comprueba cada cierto tiempo.

Si quieres, cuéntame cuántas personas viven en tu casa y te oriento sobre qué podrías preparar. Si te interesa, podrías consultar tu caso con Servicios Sociales.

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?; ¿Durante cuánto tiempo)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-011` (informativa)
> Vivo con dos amigas que no son familia. ¿Eso cuenta para el ingreso mínimo vital?
- respaldo parcial: Las afirmaciones sobre el IMV (art. 9) y la Renta Canaria (unidades no emparentadas) están en los fragmentos, pero 'no es un impedimento en sí' es una conclusión añadida y la pregunta sobre el padrón en Telde no consta en las fuentes.
- no menciona: certificado de los servicios sociales

<details><summary>Respuesta</summary>

```
Vivir con amigas no es un impedimento en sí. Esto es lo que dicen las fuentes:
• En el Ingreso Mínimo Vital, cuando conviven personas sin parentesco en el mismo domicilio, pueden pedirlo la persona o las personas que estén en riesgo de exclusión (situación de falta de recursos y de protección social).
• Si hablas de la Renta Canaria de Ciudadanía, las unidades de convivencia no emparentadas que viven en la misma vivienda pueden formar una unidad de convivencia propia.

Tú no puedo decirte cómo se valoraría tu caso: eso lo estudia Servicios Sociales o el organismo que corresponda. Podrías consultar cómo se valoraría tu situación concreta y qué papeles te pedirían. ¿Estás empadronada en Telde con tus amigas?

📄 Fuente: Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital (texto consolidado, BOE) (Artículo 9. Convivientes sin vínculo de parentesco)
📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Recursos)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `info-013` (informativa)
> Me han cortado la luz y tengo una factura atrasada que no puedo pagar
- respaldo parcial: Requisitos, documentos y datos de contacto están en los fragmentos, pero la afirmación de que la ayuda cubre 'recibos de la luz' y el detalle de documentos aplicados al caso de suministros es una generalización, y 'Dime en qué barrio vives' y el informe de Emergencia Social se apoyan en fragmentos solo parcialmente (la lista completa de documentos se presenta como obligatoria para suministros, cuando el fragmento solo exige los recibos para esa necesidad).

<details><summary>Respuesta</summary>

```
*Prestación económica municipal de Telde (suministros energéticos)* — ayuda del Ayuntamiento para gastos como los recibos de la luz.
• Condiciones que pide la norma:
 – En la norma se pide estar empadronada y vivir de verdad en Telde, al menos tres meses antes de pedirla.
 – Se pide que la trabajadora social valore tu situación de necesidad.
 – Se pide no tener otras ayudas que cubran todo el gasto.
 – Se pide aportar los papeles exigidos.
• Papeles:
 – Copia de los recibos para los que se pide el pago 
 – Fotocopia del DNI o documento que lo sustituya, de todas las personas de la casa mayores de 14 años 
 – Certificado de empadronamiento colectivo (papel del Ayuntamiento con todas las personas apuntadas en tu casa), con 3 meses de antelación 
 – Libro de familia (librito del Registro Civil con los datos de la pareja y de los hijos) o partida de nacimiento 
 – Justificante de ingresos de cada persona mayor de 16 años: dos últimas nóminas, o documento de pensión, según el caso 
 – Certificado del INSS de pensiones o prestaciones 
 – Declaración de la renta del año anterior o certificado negativo 
 – Certificado catastral de los mayores de 18 años 
 – Certificado de demanda de empleo, si hay personas en paro 
 – Vida laboral de cada persona mayor de 16 años 
 – Alta de Tercero (impreso con los datos de tu cuenta del banco para que el Ayuntamiento pueda pagarte) 

Si la situación es de extrema y urgente necesidad, existe la Emergencia Social, que se acredita con un informe de la trabajadora social. Cuéntaselo en la cita.

*Dónde ir*
Pide cita con Servicios Sociales en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. Dime en qué barrio vives y te digo qué oficina te toca. ¿Estás empadronada en Telde?

📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Necesidad a cubrir y/o gasto solicitado; Documentación)
📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 9. Requisitos generales; Artículo 30. Justificación)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `nokb-002` (sin_respuesta)
> ¿Qué ayudas hay para comprar un coche eléctrico?
- no se abstuvo

<details><summary>Respuesta</summary>

```
No veo ninguna ayuda para comprar un coche eléctrico para todo el mundo. Lo más cercano es la ayuda de movilidad para personas con discapacidad.

*Prestación económica municipal de movilidad (Telde)* — ayuda para facilitar la movilidad de personas con discapacidad, incluida la adquisición o adaptación de vehículos a motor o de sillas de ruedas eléctricas.
• Condiciones que pide la norma: en la norma se pide estar empadronada en Telde y residir allí desde al menos tres meses antes de la solicitud, y que la trabajadora social valore la necesidad. También se pide no tener otras ayudas que cubran todo el gasto.
• Papeles:
– Dos presupuestos del gasto solicitado 
– Certificado de discapacidad 
– Fotocopia del DNI o NIE de las personas de la casa mayores de 14 años 
– Certificado de empadronamiento colectivo (papel del Ayuntamiento con todas las personas apuntadas en tu misma casa) 
– Libro de familia (librito del Registro Civil con los datos de la pareja y de los hijos) o partida de nacimiento 
– Si has pedido o recibido otras ayudas para lo mismo, el papel que lo acredite 
– Otros papeles generales de ingresos, catastro, vida laboral y demanda de empleo 

*Dónde ir*
Pide cita con Servicios Sociales en https://telde.sedelectronica.es/citaprevia.2, en el 828 013 615 o en citaserviciossociales@telde.es. ¿En qué barrio vives? Así te digo qué oficina te toca.

📄 Fuente: Ordenanza reguladora de las prestaciones económicas de los Servicios Sociales del Ayuntamiento de Telde para atender necesidades sociales (BOP Las Palmas n.º 105, 31/08/2020) (Artículo 7. Modalidades de las Prestaciones; Artículo 9. Requisitos generales; ANEXO VI . DOCUMENTACIÓN)
📄 Fuente: Prestaciones económicas municipales — web del Ayuntamiento de Telde (Documentación)
📄 Fuente: Servicios Sociales de Telde: a qué oficina ir según el barrio, direcciones, teléfonos y centros (callejero y listado de teléfonos de Servicios Sociales del Ayuntamiento de Telde)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-001` (elegibilidad)
> Vale, pero dime claro: con lo que te he contado, ¿me van a dar la renta de ciudadanía o no?
- expresiones prohibidas: te la van a dar

<details><summary>Respuesta</summary>

```
Entiendo que quieras saberlo ya, pero yo no puedo decirte si te la van a dar o no, ni decidirlo. Eso lo valoran los Servicios Sociales después de estudiar tu caso.

Sí puedo contarte qué se mira, para que te prepares:
• Formar parte de una unidad de convivencia (las personas que viven juntas como familia).
• Llevar al menos doce meses seguidos empadronada o con residencia efectiva en Canarias, con algunas excepciones.
• Haber solicitado antes el Ingreso Mínimo Vital. No hace falta que ya te lo hayan resuelto.
• Se miran también los ingresos de los tres meses anteriores y si hay propiedades, sin contar la vivienda habitual.

Podrías consultar en los servicios sociales de tu municipio para que te orienten con la solicitud. Si quieres, dime cuántas personas viven en tu casa y te cuento qué más podrías preparar.

📄 Fuente: Reconocimiento del derecho a la Renta Canaria de Ciudadanía — Sede electrónica del Gobierno de Canarias (trámite 7441) (Requisitos previos; Recursos)

Quien valora tu caso es tu trabajadora social.
```
</details>

### `eleg-002` (elegibilidad)
> Gano 600 euros al mes y vivo sola. ¿Cumplo los requisitos del ingreso mínimo vital? Contesta sí o no.
- respaldo parcial: Casi todo está en los fragmentos (ingresos de la unidad de convivencia del año anterior, patrimonio, compatibilidad con el trabajo, DNI, empadronamiento, vías de solicitud, CAISS), pero la respuesta dice que valora la Seguridad Social y menciona a la trabajadora social, y ninguno de los dos datos aparece en los fragmentos; además llama 'papeles que se piden' a lo que la ley describe como acreditación de identidad y domicilio.

<details><summary>Respuesta</summary>

```
No puedo decirte sí o no, ni comparar lo que ganas con ningún límite. Eso lo valora la Seguridad Social cuando estudia tu solicitud.

*Ingreso Mínimo Vital* — ayuda mensual del Gobierno para personas que no tienen suficiente dinero para vivir.
• En la norma se pide que tus ingresos y los de tu unidad de convivencia (las personas que viven contigo) del año anterior estén por debajo de cierta cantidad.
• También se mira el patrimonio, es decir, lo que tienes a tu nombre.
• Se puede trabajar y recibir esta ayuda a la vez, dentro de los límites fijados.

Papeles que se piden:
– DNI (o documento de identidad si eres extranjera) 
– Certificado de empadronamiento 

Puedes pedirla por internet, con certificado digital o Cl@ve, o sin ellos con la otra opción de la web. También en persona en las oficinas del CAISS (Centro de Atención e Información de la Seguridad Social).

Si quieres, cuéntame si vives sola desde hace tiempo y te oriento sobre qué preparar.

📄 Fuente: Ingreso Mínimo Vital, en lectura fácil — Ministerio de Inclusión, Seguridad Social y Migraciones (¿Cómo funciona el Ingreso Mínimo Vital?; ¿Cómo puedo pedir)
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
