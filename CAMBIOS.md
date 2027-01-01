## 2027-01-01 · Procuraduría: fecha tentativa de la prueba, 17 de abril (cartilla.enc)
- **Por qué:** la cartilla decía "mayo de 2027" en dos sitios y el sitio web ya decía 17 de abril, fecha tentativa anunciada por el procurador. Aprobado por Ariel con "Publica así a todo".
- **Qué:** se corrige la lección de etapas del concurso y la nota del plan semanal; la fecha por defecto del plan pasa de 2027-05-16 a 2027-04-17. Siempre se dice que no es oficial.
- **Qué falta:** cambiarla cuando salga la citación. El marcador CE-PUB ya está recalculado.

## 2027-01-01 · Términos: concursos disponibles y precios del SENA 4 (sitio.pak)
- **Por qué:** la sección 1 solo nombraba DIAN y Procuraduría, y la 7 no tenía los precios del SENA 4. Aprobado por Ariel con «Publica».
- **Qué:** sección 1 con los cinco concursos que se venden; sección 7 con los precios del SENA 4 y el aviso de proceso suspendido.
- **Qué falta:** nada.

## 2027-01-01 · Términos: fecha de los valores 2027 (sitio.pak)
- **Por qué:** los valores ya eran los de 2027, pero el texto decía que regían desde el 26 de noviembre de 2026.
- **Qué:** la actualización y la vigencia de los valores pasan al 1 de enero de 2027. No cambia ninguna otra condición.
- **Qué falta:** por decidir con Ariel: precios del SENA 4 en la sección 7 y lista de concursos en la sección 1.

## 2027-01-01 · Precios 2027 en los mensajes de WhatsApp de cada cargo (sitio.pak)
- **Por qué:** el mensaje escrito en el botón de WhatsApp conservaba el precio de 2026; lo vio Ariel.
- **Qué:** 2.418 enlaces en 840 páginas pasan al precio 2027, igual al que muestra cada página. También «desde $55.000» en la encuesta.
- **Cómo:** en esos enlaces el signo $ va como %24. En el próximo cambio de precios hay que buscar las dos formas.
- **Qué falta:** nada.

## 2027-01-01 · Precios 2027: cada precio sube $5.000 (sitio.pak, php.pak y cartilla.enc)
- **Por qué:** Ariel lo pidió el 31 de diciembre («mañana sube cada precio 5.000»).
- **Qué:** 50 pasa a 55, 55 a 60, 60 a 65, 65 a 70 y 70 a 75 mil, en el sitio, el chat, el admin y la cartilla. No cambian el Plan Plus (+$20.000) ni Abogados ($99.000). Se retira la plantilla de correo del último día de precios 2026.
- **Cómo:** reemplazo automático y CE-PUB recalculado.
- **Qué falta:** wompi.php no está en el repositorio. Ariel debe dejar wp_alza() en 15000 desde el 1 de enero; sin ese cambio se cobra el precio anterior.

## 2026-12-31 · Saludo de año nuevo 2027 (sitio.pak)
- **Por qué:** Ariel aprobó publicar el saludo y pidió publicarlo siempre en Facebook, Instagram, X y la página web.
- **Qué:** guias/noticia-feliz-ano-nuevo-2027, sus dos imágenes, la tarjeta en noticias-concursos y el sitemap.
- **Cómo:** herramientas/noticias/mk_saludo_2027.py, que reutiliza el molde de las noticias.
- **Qué falta:** nada.

## 2026-12-31 · Noticia: presidente de la CNSC para 2027 (sitio.pak)
- **Por qué:** la CNSC lo informó el 30 de diciembre; Ariel aprobó publicarla.
- **Qué:** guias/noticia-cnsc-presidente-2027-edwin-ruiz-moreno, su imagen, la tarjeta en noticias-concursos y el sitemap.
- **Cómo:** herramientas/noticias/mknot_cnsc_2026_12_31.py y og_cnsc_2026_12_31.py. Fuentes: portada y perfil del comisionado en cnsc.gov.co.
- **Qué falta:** nada. Los precios 2027 se publican el 1 de enero.

## 2026-12-31 · Correo «Último día de precios 2026» (cartilla.enc y sitio.pak)
- **Por qué:** Ariel pidió escribir a quienes se registraron y no han comprado, con permiso de mercadeo («Publica correo»).
- **Qué:** plantilla comercial «⏳ Último día de precios 2026» en Email marketing, con su imagen og-correo-ultimo-dia-2026.png.
- **Cómo:** se agrega a MSG_TPL (com:true) y MSG_IMG; CE-PUB recalculado. No se envía nada solo.
- **Qué falta:** prueba a info@ y envío, que confirma Ariel. Sirve solo el 31 de diciembre.

## 2026-12-30 · Admin: buscador de cargo por OPEC para CAR (cartilla.enc)
- **Por qué:** Ariel no podía escoger el cargo de un cliente CAR por OPEC (caso 251074); CAR solo dejaba elegir el nivel. Aprobado por Ariel.
- **Qué:** en Administrar, «Cambiar nivel y cargo», CAR tiene buscador por OPEC, nombre o corporación con las 1.389 ofertas; el nivel se toma del cargo. ESE 2 y SENA 4 siguen sin buscador en el admin.
- **Cómo:** se agregan las ofertas a CE_CG a partir de d-car y se quita CAR de la excepción en nvc. CE-PUB recalculado (59184808). No se tocó ningún s-* ni br-*. Probado a 400 px: busca, elige y guarda 251074.
- **Qué falta:** el cargo guardado en el admin es informativo; el cliente escoge su oferta al entrar.

## 2026-12-30 · Simulacro de Procuraduría con cuatro opciones (cartilla.enc)
- **Por qué:** un aspirante señaló que las pruebas anteriores usaron cuatro opciones; Ariel decidió manejar cuatro mientras sale la guía del concurso («Publica»).
- **Qué:** las 30 preguntas del simulacro pasan de 3 a 4 opciones. No cambian los enunciados ni las respuestas correctas; la correcta no es la opción más larga y queda repartida entre A, B, C y D.
- **Cómo:** solo se reemplazó el bloque fp-simulacro-procuraduria; CE-PUB no cambia porque el bloque va después del marcador.
- **Qué falta:** las preguntas de la cartilla de Procuraduría siguen con 3 opciones.

## 2026-12-29 · Acceso: un computador y un celular a la vez (php.pak)
- **Qué:** cada código de cliente puede estar abierto en un computador y en un celular al mismo tiempo. Un segundo equipo del mismo tipo cierra el anterior de ese tipo.
- **Por qué:** con el límite de un solo equipo, una clienta quedaba por fuera al alternar equipos; Ariel pidió permitir un computador y un celular, nada más.
- **Cómo:** en acceso/lib.php (ce_equipo_validar) cada equipo se marca como «pc» o «cel» según el navegador; las sesiones antiguas sin marca se conservan si su cupo está libre. Se actualizó el texto de Seguridad. Probado con un simulador en PHP.
- **Qué falta:** confirmar con clientes reales.

## 2026-12-30 · Dos noticias nuevas: Territorial y UApA, y DIAN 2676 (sitio.pak)
- POR QUÉ: avisos de la CNSC del 28 y 29 de diciembre. Ariel pidió publicar las novedades de los concursos («Publica»).
- QUÉ: guias/noticia-territorial-uapa-resultados-requisitos-20-enero-2027 y guias/noticia-dian-2676-respuestas-reclamaciones-sin-fecha (con imagen para compartir), tarjetas en noticias-concursos y sitemap.
- CÓMO: herramientas/noticias/mknot_cnsc_2026_12_30.py y og_cnsc_2026_12_30.py. Fuentes: cnsc.gov.co/node/72000 y /node/72116.

## 2026-12-29 · SENA 4: 25 lecciones administrativas y de bibliotecas
- **Qué:** cuatro capítulos nuevos marcados «Nuevo»: Gestión administrativa (6), Procesos de talento humano (6), Gestión documental y archivo (6) y Bibliotecas (7), con 50 preguntas de caso.
- **Por qué:** los instructores de esas cuatro áreas tenían los temas técnicos de su ficha sin lección.
- **Cómo:** cada capítulo se conectó a su área. Probadas las 394 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: 10 lecciones de contabilidad y finanzas
- **Qué:** capítulo nuevo marcado «Nuevo», Contabilidad y finanzas (10 lecciones, 21 preguntas de caso): marco NIF, partida doble, estados financieros, indicadores, nómina, impuestos, costos, tesorería, control y riesgos, y crédito y cartera.
- **Por qué:** los instructores de Contabilidad, Finanzas y Servicios Financieros tenían los temas técnicos de su ficha sin lección.
- **Cómo:** se conectó el capítulo a las tres áreas. Probadas las 369 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: 18 lecciones técnicas de comercio y ventas
- **Qué:** tres capítulos nuevos marcados «Nuevo»: Mercadeo y ventas (9), Negociación internacional (5) y Contact center y BPO (4), con 36 preguntas de caso. Se asignan a los cuatro cargos de instructor de la red Comercio y Ventas.
- **Por qué:** esos cargos tenían entre 18 y 31 temas técnicos de su ficha en «por estudiar», sin lección.
- **Cómo:** se verificaron las normas y se incluye la Ley 2586 de 2026 (nuevo régimen sancionatorio aduanero). Queda pendiente el tema de inglés A2 del instructor de Contact Center. Probadas las 359 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: 22 lecciones técnicas de logística y producción
- **Qué:** cuatro capítulos nuevos marcados «Nuevo»: Logística (6), Producción industrial (6), Sistema integrado de gestión (5) y Seguridad y salud en el trabajo para instructores (5), con 44 preguntas de caso. Cada uno se asigna a su cargo de instructor.
- **Por qué:** esos cuatro cargos tenían entre 19 y 28 temas técnicos de su ficha en «por estudiar», sin lección. Con esto queda cubierta toda la red Logística y Gestión de la Producción.
- **Cómo:** se incluyen los cambios recientes que la ficha no trae: ISO 9001 e ISO 14001 versión 2026, ISO 45001 en lugar de OHSAS 18001 y Decreto 1072 de 2015 en lugar del 1443 de 2014. Probadas las 341 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: capítulo nuevo de procesamiento de alimentos (10 lecciones)
- **Qué:** capítulo «Procesamiento de alimentos» con 10 lecciones marcadas «Nuevo» y 24 preguntas de caso. Se asigna a los seis cargos de instructor de alimentos: frutas y verduras, chocolatería, panadería, cárnicos, lácteos y pescados.
- **Por qué:** esos cargos tenían 17 temas técnicos de su ficha en «por estudiar», sin lección. Es la primera familia técnica de instructores que queda cubierta.
- **Cómo:** normas verificadas en fuente oficial (Resolución 2674 de 2013, Decreto 60 de 2002, resoluciones 5109 de 2005 y 810 de 2021). Probadas las 319 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: quedan ilustradas todas las lecciones (84 más)
- **Qué:** bienes, talento humano, seguridad y salud, gestión documental a fondo, tecnología, procedimiento administrativo, argumentación jurídica, penal, auditoría, comunicación, bibliotecología y responsabilidad social suman mapas mentales, flujos, cuadros comparativos, gráficos y autoevaluación. La lección de Gobierno Digital se actualiza al Decreto 767 de 2022.
- **Por qué:** completar el pedido de Ariel de lecciones más pedagógicas en todo el concurso SENA; el Decreto 1008 de 2018 ya fue subrogado y la lección lo mostraba como vigente.
- **Cómo:** promedio de 3,9 recursos visuales y 13 ilustraciones por lección, cerca de un 35 % menos que Docentes (6,6 y 20). Probadas las 309 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: 122 lecciones generales con mapas, flujos y comparadores
- **Qué:** Constitución, Estado, integridad, disciplinario, petición y tutela, servicio al ciudadano, gestión documental, ofimática, MIPG y control interno, planeación, contratación y presupuesto suman mapa mental, flujo de pasos, cuadro comparativo, gráficos y tres preguntas de autoevaluación por lección.
- **Por qué:** Ariel pidió que todas las lecciones del SENA fueran más pedagógicas, con un 30 % menos de ilustraciones que Docentes. Van 213 de 309 lecciones.
- **Cómo:** los textos legales literales no se tocaron; los cuadros se insertan antes de cada subtítulo. Probadas las 309 lecciones en ancho de celular, sin desbordes ni errores.

## 2026-12-29 · SENA 4: lecciones más completas, ilustradas y con los documentos propios del SENA
- **Qué:** las 91 lecciones propias del SENA suman mapas mentales, flujos, comparadores, gráficos de barras, precisiones, caso resuelto y autoevaluación. Entran 12 lecciones nuevas con documentos del SENA: Código de Integridad, Programa de Transparencia y Ética Pública, trato digno, protocolo de atención, PQRSD, política de riesgos y su materialización, política de archivos, seguridad de la información, plan de SST 2026, Plan Estratégico 2023-2026 y el motivo de la suspensión. Hay 15 preguntas de caso nuevas. Las 12 habilidades pedagógicas comunes a los instructores pasan de «Por estudiar» a los capítulos que las cubren.
- **Por qué:** Ariel pidió lecciones menos básicas y más pedagógicas, con un 30 % menos de ilustraciones que Docentes, y contenido según el manual de funciones.
- **Cómo:** biblioteca visual de Docentes (dv) con motor kit.py. Las citas largas y las tablas ya no se salen de la pantalla del celular. Probadas las 309 lecciones en ancho de 390 px, sin desbordes ni errores. Las 206 lecciones reutilizadas de otros concursos siguen en la próxima tanda.

## 2026-12-28 · SENA 4: el selector de cargo ya funciona en el celular
- **Qué:** la lista desplegable de cargos se cambia por una lista de botones: se elige el nivel o se escribe el cargo, se toca y entra directo a los temas.
- **Por qué:** en Chrome de Android la lista se quedaba trabada y no seleccionaba el cargo (lo reportó Ariel con captura).
- **Cómo:** función gate() de s-sena, sin select de cargo. Probado con toque en pantalla de celular, con todos los niveles y con un código de solo instructor.

## 2026-12-28 · SENA 4: precios por nivel y página de pago
- **Qué:** precios 2026 del SENA 4: asistencial $55.000, técnico $60.000, profesional $65.000, instructor $65.000 y asesor $70.000 (Plus +$20.000). Quedan en Ventas del admin (lib.php y cartilla) y en pagar.html, con un aviso de que el proceso está suspendido y sin fecha de prueba. «Todos los niveles» no tiene precio de lista: se escribe a mano.
- **Por qué:** Ariel aprobó la escala propuesta con $5.000 más en cada nivel.
- **Cómo:** la opción SENA de pagar.html aparece sola cuando acceso/wompi.php?vende=1 responde sena:true. wompi.php no está en el repositorio: Ariel debe subirlo por cPanel. wp_precio_base trae 45/50/55/55/60 mil y wp_alza suma 10.000; no cambiar las dos cosas a la vez.
- **También:** cuando un cliente compraba por Wompi un segundo concurso o nivel, wompi.php unía los planes con coma y la cartilla y el admin solo entendían «+». Ahora se aceptan las dos formas y el wompi.php nuevo une con «+».

## 2026-12-28 · Admin: concurso SENA 4 con sus cinco niveles
- **Qué:** SENA 4 queda como un concurso más del admin: crear códigos (empiezan por N-), activar o quitar el concurso a un código, ventas, clientes, filtros, correos, finanzas, avance, puesto anónimo y entornos de prueba («Ver como»). Niveles: asistencial, técnico, profesional, instructor, asesor o todos. El cliente con código SENA la ve en Mi panel y solo encuentra los cargos de su nivel; su avance se guarda en el servidor. También se corrige un error viejo: a los clientes con más de un concurso el botón «Cambiar de concurso» les fallaba.
- **Por qué:** Ariel pidió crear el concurso en el admin para administrar todo lo del SENA 4.
- **Cómo:** claves sena-asi/tec/pro/ins/ase/todos en lib.php, api.php, index.php y en la cartilla; los bloques de SENA pasan antes de pub-data y el servidor los entrega como archivo aparte, igual que ESE. Clave de avance: sena-env-sena-todos-v1.
- **Falta:** precio. Mientras no se defina, SENA suma $0 en Ventas (se puede escribir el valor a mano) y no se vende por la página ni por Wompi.

## 2026-12-28 · Acceso: la cartilla SENA 4 queda protegida como módulo de pago
- **Qué:** acceso/index.php trata «sena» igual que Procuraduría: el contenido solo se entrega a quien tenga un plan que incluya SENA o al administrador; a los demás el servidor les responde 403 y la página les llega sin esos datos.
- **Por qué:** Ariel pidió que la cartilla del SENA sea exclusiva de quienes pagan, con el mismo nivel de seguridad de Procuraduría. Antes dependía solo del marcador CE-PUB; si se desfasaba, el contenido podía llegar a otros clientes.
- **Cómo:** «sena» en ce_mods_dueno, en ?js= (sena y dsena) y en los dos recortes de la página. Probado con PHP: Procuraduría, CAR, plan desconocido, cuenta gratis, SENA y administrador, con el marcador bien y desfasado.
- **Falta:** precio, códigos y pago (lib.php, api.php, wompi.php); hoy no se pueden crear códigos SENA.

## 2026-12-28 · Cartilla SENA 4: primera versión, visible solo para el administrador
- **Qué:** cartilla nueva del concurso SENA 4 con la estructura y el diseño de Procuraduría: selector de cargo, portada por núcleos con franjas, «Tu empleo por dentro», plan de estudio por módulos, simulacro, fichas de repaso y novedades. Trae 633 perfiles (Asistencial 8, Técnico 57, Profesional 381, Instructor 153, Asesor 34), 67 capítulos, 297 lecciones y 924 preguntas. Los capítulos de cada cargo salen de los conocimientos de su ficha. También se corrigió el marcador CE-PUB, que estaba corrido 1.098 bytes.
- **Por qué:** Ariel pidió crear la cartilla del SENA igual a la de Procuraduría y con el contenido según el manual de funciones de cada cargo. Queda solo para el administrador porque faltan el precio y los códigos de acceso en el servidor.
- **Cómo:** todo va DESPUÉS de pub-data (t-sena, d-sena, s-sena, ce-sena); el servidor le corta esa parte a los clientes usando el marcador CE-PUB. **No desfasar el marcador**: si queda mal, esos datos viajarían a los clientes. pub.sh ahora se detiene si está desfasado. El avance se guarda con la clave plan2676-sena-env-v1, que ya se sincroniza con el servidor. Fuentes: Resoluciones 1458 de 2017 y 1-0674 de 2024, y normas oficiales del SENA. Las lecciones generales se reutilizan de Procuraduría, CAR y ESE. Textos fuera del repositorio (contenido de pago).
- **Falta:** lecciones de los conocimientos técnicos de cada área de instructor (aparecen como «Por estudiar»). Para vender: agregar «sena» en acceso/index.php, lib.php, api.php y wompi.php, y mover los bloques antes de pub-data.

## 2026-12-27 · Cartilla ESE 2: respuestas correctas de tres módulos
- **Qué:** corregí la respuesta marcada como correcta en 63 preguntas: 21 de Seguridad y salud en el trabajo, 20 de Promoción y prevención, 20 de Sistemas y 2 de Equipos biomédicos, en los tres niveles (asistencial, técnico y profesional). También precisé la pregunta y la lección de Urgencias sobre quién responde en el traslado: si la ambulancia es de otra empresa, aplica el artículo 2.5.3.2.16 del Decreto 780 de 2016.
- **Por qué:** la opción marcada no coincidía con la explicación de la misma pregunta, desde la primera versión de la cartilla. Revisé cada clave contra su explicación. Los enunciados y las opciones no cambiaron.

## 2026-12-27 · Cartilla Docentes: tanda 19, educación física, ética y tecnología (44 lecciones)
- **Qué:** 13 lecciones de educación física, 18 de ética y 13 de tecnología pasan al formato ilustrado. Se quita la mención a Supérate: el programa vigente se llama Juegos Intercolegiados Nacionales.
- **Por qué:** con esta tanda quedan ilustradas todas las lecciones de Docentes; Mindeporte usa hoy el nombre Juegos Intercolegiados Nacionales. Van 619 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 18, educación artística (33 lecciones)
- **Qué:** las 33 lecciones de artística (base común, música, danzas, artes escénicas y artes plásticas) pasan al formato ilustrado. Se corrige el glosario de compás (el pasillo va en 3/4 y el bambuco en 6/8, como ya decía otra lección) y se completa la equivalencia de la semicorchea.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato; dos lecciones de música decían cosas distintas sobre el bambuco. Van 575 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 17, filosofía y religión (26 lecciones)
- **Qué:** 14 lecciones de filosofía y 12 de educación religiosa pasan al formato ilustrado. Los mapas viejos se reemplazan por cuadros con los mismos autores, ideas y normas.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato. Van 542 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 16, sociales y económicas (28 lecciones)
- **Qué:** 16 lecciones de ciencias sociales y 12 de ciencias económicas y políticas pasan al formato ilustrado. La JEP deja de aparecer dentro de la rama judicial y queda en el marco del Acuerdo Final.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato; la JEP tiene régimen legal propio y no hace parte de la rama judicial. Van 516 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 15, biología, química y física (32 lecciones)
- **Qué:** 14 lecciones de biología y práctica de aula, 9 de química y 9 de física pasan al formato ilustrado. Los mapas viejos se reemplazan por cuadros que conservan sus fórmulas y datos.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato. Van 488 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 14, ciencias naturales, física y química (29 lecciones)
- **Qué:** 29 lecciones del bloque de ciencias naturales (base común, física y química) pasan al formato ilustrado. Las cifras de miles quedan con punto (1.200 kg), porque con espacio se partían en dos renglones en el celular.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato. Van 456 de 619 lecciones ilustradas.

## 2026-12-27 · Cartilla Docentes: tanda 13, inglés ilustrado (23 lecciones)
- **Qué:** las 23 lecciones de inglés de secundaria pasan al formato ilustrado (definición, mapa, qué significa, clave y Compruébalo). Se precisa la Resolución 018035 de 2021: publica la lista de exámenes que certifican el nivel de lengua.
- **Por qué:** sigue el plan de tener todas las lecciones de Docentes con el mismo formato; la frase anterior le atribuía a esa resolución una exigencia que no trae. Van 427 de 619 lecciones ilustradas.

## 2026-12-27 · Docentes: duodécima tanda de lecciones ilustradas (lengua castellana completa)
- **Qué:** pasan al formato ilustrado las 25 lecciones de humanidades y lengua castellana. Se actualiza la regla de la tilde en «solo»: se escribe sin tilde y la RAE la admite, como opción, si quien escribe percibe ambigüedad.
- **Por qué:** seguir con el formato aprobado y corregir una regla desactualizada. Van 404 de 619 lecciones ilustradas.

## 2026-12-27 · Docentes: undécima tanda de lecciones ilustradas (matemáticas completa)
- **Qué:** pasan al formato ilustrado las 25 lecciones de matemáticas, las 7 que faltaban de competencias funcionales de secundaria y la de funciones del docente de área: 33 en total. Se corrige un promedio mal calculado (era 3,24 y es 3,39) en dos lecciones y en la explicación de una pregunta; se arregla la lección de inecuaciones, donde el signo "<" cortaba el texto; y se cambia un "verifica la norma" por la norma exacta del SIEE.
- **Por qué:** seguir con el formato aprobado y corregir errores encontrados al revisar. Con esta tanda queda ilustrada toda el área de matemáticas.

## 2026-12-26 · Docentes: décima tanda de lecciones ilustradas (primaria completa)
- **Qué:** pasan al formato ilustrado las 32 lecciones que faltaban de primaria (funciones, evaluación, SIEE, casos de sociales y funciones con norma) y las 27 de secundaria que tienen el mismo contenido: 59 en total. Se corrige el nombre del PIAR y se pone su texto literal del Decreto 1421 de 2017; se precisa que la no promoción la decide la instancia que fije el SIEE; se cambia una cita por el estándar de sexto a séptimo del Ministerio de Educación (2004); y se corrige una frase en la ruta de maltrato.
- **Por qué:** seguir con el formato aprobado. Con esta tanda quedan ilustradas todas las lecciones de primaria.

## 2026-12-26 · Procuraduría: corrección de la ficha del cargo 260 (Sustanciador 4SU-08) y de propósitos cortados
- **Qué:** en la convocatoria 260-2026 se ponen completos el propósito, los procesos y la ubicación de los 41 cargos por dependencia y ciudad, y se retira el núcleo de conocimientos comunes, porque la convocatoria dice "No aplica". Lo mismo se aplica a la convocatoria 364, que también dice "No aplica". En otras 144 convocatorias el propósito, que salía cortado a mitad de frase, vuelve a mostrarse completo con el texto del manual.
- **Por qué:** al comparar la cartilla con el PDF oficial (Resolución 243 de 2026, versión 4) la ficha mostraba datos cortados y capítulos que la convocatoria no exige.
- **Queda pendiente:** 50 convocatorias siguen con el propósito cortado y hay que revisarlas una por una con su PDF; en otras 12 los procesos también salen incompletos.

## 2026-12-26 · Docentes: novena tanda de 30 lecciones ilustradas (directivos y orientadores)
- **Qué:** pasan al formato ilustrado 5 lecciones del coordinador, 8 del director rural, 16 del orientador y 1 de preescolar. Se aclara quién aprueba el SIEE: pasa por el consejo académico (Decreto 1075, artículo 2.3.3.3.3.11, numeral 1) y se aprueba en sesión del consejo directivo (artículo 2.3.3.3.3.8, numeral 3), en la lección y en la explicación de una pregunta. Se pone el texto literal de la función 2 del orientador, que tenía una cita equivocada, y se precisa la definición de situaciones Tipo III. Se retira de dos lecciones del orientador el texto que repetía otras lecciones.
- **Por qué:** seguir con el formato aprobado y corregir citas. Con esta tanda quedan ilustradas todas las lecciones de directivos y de orientadores.

## 2026-12-26 · Docentes: octava tanda de 30 lecciones ilustradas (directivos)
- **Qué:** pasan al formato ilustrado 8 lecciones de gestión y Guía 34, 7 de funciones del rector y director, 6 de funciones del coordinador, 7 propias del rector y 2 del coordinador. En «Convivencia: la ruta que debes activar tú» se cambia un artículo que no correspondía (era de primera infancia) por la Ley 1620, artículo 31, y el Decreto 1965, artículo 43. En el caso del techo dañado, proteger a los estudiantes pasa a ser el primer paso. Se aclara qué hace el Consejo Académico y qué hace el Consejo Directivo ante un reclamo de evaluación.
- **Por qué:** seguir con el formato aprobado y corregir lo que no ajustaba. Ariel autorizó publicar las tandas de lecciones sin pedirle permiso cada vez.

## 2026-12-26 · Docentes: séptima tanda de 30 lecciones ilustradas
- **Qué:** pasan al formato ilustrado las 21 lecciones que faltaban de competencias, ética, psicotécnica y entrevista (comunes a todos los cargos) y 9 de gestión de directivos. En las lecciones de directivos había 23 títulos sin texto debajo; ahora llevan los artículos literales (Decreto Ley 1278, Leyes 115, 715, 1581, 1620 y 1755, y Decreto 1075). Se cambian por el texto literal los artículos 4 y 6 del Decreto Ley 1278 y el 33 de la Ley 1098. Se retira el ISCE y se actualizan los grados de las pruebas Saber.
- **Por qué:** seguir con el formato aprobado y completar contenido que faltaba. Con esta tanda quedan ilustradas todas las lecciones comunes a los cuatro cargos.

## 2026-12-26 · Docentes: sexta tanda de 30 lecciones ilustradas
- **Qué:** pasan al formato ilustrado las 3 lecciones que faltaban de razonamiento cuantitativo y comprensión lectora, las 25 de convivencia, inclusión, evaluación y talleres de casos, y 2 competencias de la entrevista (liderazgo y comunicación). Se agregan los artículos literales del Decreto 1075 de 2015 sobre evaluación de estudiantes (objeto, propósitos, contenido del SIEE, escala, promoción y promoción anticipada). Se corrige el tercer propósito de la evaluación en las lecciones y en dos preguntas, y se retira el video «Evaluar para aprender», que lo decía mal.
- **Por qué:** seguir con el formato aprobado y ajustar el texto a la norma: el tercer propósito es apoyar a los estudiantes con debilidades y con desempeños superiores, no revisar la práctica del docente.

## 2026-12-26 · Docentes: evaluación de desempeño con la norma vigente
- **Qué:** se rehacen las 5 lecciones de evaluación de desempeño, en formato ilustrado, con el Decreto 1075 de 2015 (que compila el Decreto 3782 de 2007) y el artículo 29 del Decreto Ley 1278: siete principios, 70 % funcionales y 30 % comportamentales, escala de 1 a 100, evidencias, notificación, recursos y consecuencias. Se cambian tres preguntas y se ajustan otras cuatro.
- **Por qué:** explicaban el instrumento anterior, con aspectos de 1 a 6 y un máximo de 84 puntos. Una pregunta daba por satisfactorio un resultado de 55 puntos, que hoy es no satisfactorio.

## 2026-12-26 · Docentes: quinta tanda de 30 lecciones ilustradas y normas corregidas
- **Qué:** pasan al formato ilustrado 14 lecciones del Estatuto Docente y el sistema escolar, 4 de normas para directivos y 12 de lectura crítica y razonamiento cuantitativo. Se cambian las citas de artículos que ya no rigen: los artículos 7, 41, 42, 43 y 62 del Decreto Ley 1278 (inexequibles) por el artículo 3 y el 13 del mismo decreto, la Ley 1952 de 2019, la Ley 1098 y el Decreto 1083 de 2015; el artículo 85 de la Ley 115, por su texto con jornada única (Ley 1753 de 2015). También se completa el artículo 84, se aclara que el rector no es representante legal, se corrige a ocho el número de integrantes del Consejo Directivo y se ajustan 10 preguntas que se apoyaban en esas normas.
- **Por qué:** seguir con el formato aprobado y evitar que un aspirante estudie normas sin vigencia. Quedan para la siguiente tanda las 5 lecciones de evaluación de desempeño, que todavía explican el instrumento anterior al Decreto 1075 de 2015.

## 2026-12-26 · Docentes: cuarta tanda de 30 lecciones ilustradas
- **Qué:** pasan al formato ilustrado los títulos habilitantes de 16 áreas de secundaria, con un mapa de las familias de títulos de cada lista; 8 lecciones del concurso (reclamaciones, ajustes razonables, experiencia, desempate, período de prueba y Decreto 1814); 5 del manual, y los límites para asignar funciones. Esas 14 estrenan definición, precisiones y caso resuelto.
- **Por qué:** cerrar los bloques del concurso y del manual con el formato aprobado. Los artículos literales no cambian.

## 2026-12-26 · Docentes: tercera tanda de 30 lecciones ilustradas
- **Qué:** pasan al formato ilustrado 10 lecciones de preescolar, 14 de primaria (incluidas las de matemáticas, lenguaje, ciencias, sociales y pensamiento computacional) y 6 del manual de secundaria. Las tablas pasan a tarjetas con ícono.
- **Por qué:** continuar el formato aprobado, en tandas de 30. Los artículos literales no cambian; las tablas se leían apretadas en el celular.

## 2026-12-26 · Docentes: segunda tanda de 30 lecciones ilustradas
- **Qué:** pasan al formato ilustrado 6 lecciones del manual y antecedentes de directivos, 12 del orientador, 4 de antecedentes del docente de aula, 4 del manual de preescolar y primaria, 2 de gestión académica y 2 de preescolar. Los ejemplos con cuentas se ven como un recibo con el total.
- **Por qué:** continuar el formato aprobado, en tandas de 30. Los artículos literales no cambian; las tablas de cuentas partían palabras en el celular.

## 2026-12-26 · Docentes: 30 lecciones ilustradas (el concurso, el manual y directivos)
- **Qué:** pasan al formato ilustrado las 18 lecciones sobre el concurso, 5 del manual común, 2 del manual de directivos, 4 del director rural y 1 del coordinador. Nuevos recursos: barras con el peso de cada prueba y rutas paso a paso.
- **Por qué:** el usuario aprobó el formato y pidió tandas de 30. Los artículos literales, las explicaciones y las precisiones no cambian. Se aclara la excepción del artículo 35 de la Ley 1098 para menores de 15 años.

## 2026-12-26 · Docentes: lecciones ilustradas del rector y glosarios corregidos
- **Qué:** seis lecciones del rector pasan al formato ilustrado (escena, "En un minuto", mapas, cuadros, pasos, caso en conversación, clave y preguntas para tocar). Los glosarios de las lecciones de Docentes vuelven a separar cada término de su definición.
- **Por qué:** continuar el formato aprobado para coordinador. El filtro de texto quitaba las etiquetas del glosario y las palabras salían pegadas. Los artículos literales y las precisiones no cambian.

## 2026-12-26 · Docentes: títulos más visibles y lecciones ilustradas (coordinador)
- **Qué:** títulos y subtítulos de las lecciones con un punto más de tamaño, en negrilla y con el color del capítulo. Seis lecciones del coordinador pasan al formato ilustrado: escena en 3D, "En un minuto", mapa mental o cifras, cuadro comparativo, pasos, caso en conversación, clave de examen y preguntas para tocar. Se ajustan los colores para el modo oscuro.
- **Por qué:** el usuario pidió una lectura más clara y un aprendizaje más rápido. Los artículos literales y las precisiones no cambian. Las ilustraciones se guardan una sola vez y se reutilizan para no aumentar el peso de la cartilla.

## 2026-12-26 (86) · Docentes: tanda 5, el concurso, el manual y los antecedentes por cargo (cartilla.enc)

- Qué: 30 lecciones comunes y de antecedentes quedan con definición, norma literal, qué significa, precisiones, caso resuelto y clave. Las cinco tablas de antecedentes (aula, orientador, rector, coordinador y director rural) traen un ejemplo con cuentas y su aporte al puntaje final. Llevan "Nuevo".
- Qué: en derechos de participación se avisa que el Decreto 1075 fija 1,32 UVT y el acuerdo habla de salarios diarios, y que vale la suma que publique la CNSC.
- Por qué: eran resúmenes cortos, sin norma ni ejemplos, y son los temas que más preguntan los aspirantes.

## 2026-12-26 (85) · Docentes: tanda 4, preescolar, primaria y saber disciplinar de primaria (cartilla.enc)

- Qué: 24 lecciones de preescolar y primaria ganan definición, artículos literales, precisiones, caso resuelto y clave, y conservan sus tablas, mapas y ejemplos. Los objetivos de los artículos 16 y 21 de la Ley 115 quedan completos. Llevan "Nuevo".
- Por qué: explicaban bien el aula, pero no traían la norma literal ni las precisiones que cambian la respuesta.

## 2026-12-26 (84) · Docentes: tanda 3, manual de secundaria y títulos por área (cartilla.enc)

- Qué: 21 lecciones del manual de secundaria quedan con definición, norma literal, qué significa, precisiones, caso y clave. Las 17 áreas traen su lista completa de títulos. Llevan "Nuevo".
- Qué: se completan títulos que faltaban (Tecnología: administración de sistemas de información y administración comercial y de sistemas; Educación Física: entrenamiento deportivo o administración deportiva) y se arregla la lista de Ciencias Económicas, que mezclaba licenciaturas con títulos profesionales.
- Qué: en Derecho se explica que no habilita Sociales y que en Económicas hubo una inclusión provisional, por lo que se debe confirmar en la OPEC.
- Por qué: un aspirante podía descartarse o inscribirse mal con la lista incompleta.

## 2026-12-26 (83) · Docentes: tanda 2, orientador, preescolar y primaria, y preescolar al Decreto 1411 de 2022 (cartilla.enc)

- Qué: 19 lecciones de orientador, preescolar, primaria y funciones de secundaria quedan con definición, norma literal, qué significa, precisiones, caso y clave. Se listan completas las 15 funciones de orientador, las 29 generales de aula y las específicas de cada nivel. Llevan "Nuevo".
- Qué: las lecciones y preguntas de preescolar pasan del Decreto 2247 de 1997 al Decreto 1411 de 2022, que lo reemplazó en el Decreto 1075. Se limpian 11 enunciados que empezaban con un pedazo de texto suelto.
- Por qué: las lecciones solo resumían la norma y la de preescolar ya no está vigente.

## 2026-12-26 (82) · Docentes: 22 lecciones de directivos rehechas y normas al día (cartilla.enc)

- Qué: 22 lecciones de rector, coordinador, director rural y manual quedan con definición, artículos literales, qué significa, precisiones, caso resuelto y clave de examen. Se listan completas las 24 funciones de rector y director rural y las 17 de coordinador. Llevan "Nuevo".
- Qué: la jornada laboral pasa al texto del Decreto 277 de 2025 (6 horas de permanencia continua) en la lección y en una pregunta; en el artículo 84 de la Ley 115 y en el artículo 10 de la Ley 715 se quitan frases declaradas inexequibles.
- Por qué: esas lecciones solo nombraban la norma y algunas usaban texto que ya no rige.

## 2026-12-26 (81) · La encuesta pasa a /guias/encuesta y guarda por suscribir.php (sitio.pak y php.pak)
- Qué: encuesta.html pasa a guias/encuesta.html; el guardado entra en suscribir.php (op "encuesta") y las preguntas van dentro de suscribir.php y admin/index.php; se quitan _encuesta.php y responder-encuesta.php; 404.html lleva de /encuesta a /guias/encuesta.
- Por qué: con la entrada (80) la página daba 404. actualizar.php solo instala páginas nuevas en guias/ y concursos/, y no acepta PHP nuevos. La imagen ya programada en redes dice /encuesta, por eso se conserva esa dirección.
- Para la otra IA: antes de crear un archivo nuevo, revisar que su ruta esté en la lista del actualizador.

## 2026-12-25 (80) · Encuesta a aspirantes en /encuesta (sitio.pak y php.pak)
- Qué: página nueva encuesta.html con 9 preguntas y correo opcional; responder-encuesta.php guarda las respuestas; _encuesta.php tiene las preguntas; Admin → /admin/?encuesta=1 muestra los porcentajes por concurso y descarga dos CSV (respuestas y correos). Imagen para redes og-encuesta.png.
- Por qué: Ariel quiere saber qué les cuesta más a los aspirantes, cómo estudian y qué precio ven justo, para mejorar las cartillas interactivas.
- Cómo: las respuestas van a ce_data/encuesta-1.jsonl con el día, sin IP ni correo. El correo va aparte, en ce_data/encuesta-1-correos.json, ordenado alfabéticamente para que no se pueda unir con las respuestas. Es obligatorio confirmar mayoría de edad y aceptar privacidad y términos. En esta página no se cargan los rastreadores de Meta y Google, ni el chat, ni el aviso de pago, ni la barra inferior (tapaba el botón Siguiente en el celular).
- Ojo: los correos solo se pueden usar para enviar los resultados; no autorizaron publicidad. Si cambian las preguntas hay que cambiarlas en encuesta.html y en _encuesta.php (se generan juntas).

## 2026-12-25 (79) · Publicidad: un caso por concurso cada mañana, del 26 al 31 de diciembre (cartilla.enc)
- Qué: 24 publicaciones nuevas en Admin → Publicidad (Procuraduría 6:00, CAR 6:20, Docentes 6:40 y ESE 2 7:00 a. m.), cada una con imagen, historia, textos por red y la respuesta para las 9:00 p. m. Las piezas de Procuraduría de las 7:00 a. m. pasan a las 2:00 p. m. entre el 26 y el 31.
- Por qué: Ariel vio que las preguntas traen más comentarios y pidió un caso por concurso para la página y los grupos todos los días a primera hora.
- Cómo: solo cambia el bloque de datos pub-data; no se toca el código del panel ni el contenido de estudio. Los casos del 27 al 31 están adaptados de preguntas de las cartillas, por pedido de Ariel; los cuatro del 26 son nuevos.

## 2026-12-24 (78) · Email marketing: plantilla «Navidad 2026» con su imagen (cartilla.enc y sitio.pak)
- Qué: plantilla nueva en Admin → Comunicación → Email marketing, «🎄 Navidad 2026 (saludo, sin ofertas)», con asunto, texto con {nombre} e imagen og-navidad-2026.png (1200x760) en la raíz del sitio.
- Por qué: Ariel pidió un correo de Navidad y Año Nuevo listo para enviar a sus clientes. Va sin precios ni botón de compra, para que sea un saludo y no un mensaje de mercadeo.
- Cómo: una entrada en MSG_TPL y otra en MSG_IMG del panel. No se envía nada al publicar.

## 2026-12-24 (77) · Procuraduría: cifras de Disciplinario al texto vigente (cartilla.enc)
- Qué: dos lecciones y tres casos usaban el texto original de la Ley 1952 de 2019. Se corrigen con la Ley 2094 de 2021: indagación previa de seis meses (decía tres), audiencia del juicio verbal entre 10 y 20 días después del auto de citación (decía 5 a 15), inhabilidad de 8 a 10 años por falta gravísima con culpa gravísima (decía 5 a 10), sanciones de faltas graves y leves, y juicio ordinario o verbal ante un funcionario distinto. Los tres casos quedan además con enunciado largo y opciones creíbles.
- Por qué: el módulo de estudio de donde salieron es anterior a la reforma, y otras lecciones de la cartilla ya traían las cifras correctas. Un aspirante podía estudiar un dato equivocado.
- Cómo: herramientas/pgn/arma44.py; los textos de las lecciones no van en el repositorio. Fuente: Ley 2094 de 2021 en Régimen Legal de Bogotá y en el normograma de MinTIC (arts. 47, 48, 208, 213 y 225 a 230 del Código).

## 2026-12-23 (76) · Procuraduría: 34 casos reescritos, 102 preguntas (cartilla.enc)
- Qué: primera tanda. Casos de Constitución, CPACA, petición y tutela, contratación y derechos humanos, y uno de cada uno de estos capítulos: Procuraduría, atención al usuario, gestión documental, disciplinario, conciliación y financiero. Enunciados más largos con datos que distraen, tres opciones creíbles, la correcta no es la más larga y las explicaciones que solo citaban un documento ahora dicen el porqué.
- Por qué: la revisión de contenidos encontró 498 preguntas de casos con la correcta como opción más larga y muchos enunciados muy cortos; se podía acertar sin saber el tema.
- Cómo: módulo pgn_casos_2027.js al final del motor. Cambia caso, opciones y explicación por huella del texto anterior y guarda ese texto en c0, porque los quiz por lección buscan sus preguntas con esa huella. Las tandas siguientes van en el mismo módulo.
- Falta: 267 casos de Procuraduría; después ESE 2 y Docentes.

## 2026-12-23 (75) · Aviso de precios en el inicio y cuestionarios sin pistas (sitio.pak y cartilla.enc)
- Qué: (1) el inicio avisa que los precios 2026 van hasta el 31 de diciembre y suben el 1 de enero de 2027; el aviso se oculta solo ese día. (2) En los cuestionarios por capítulo de Procuraduría, Docentes, ESE 2 y DIAN se quitan las preguntas armadas con las fichas, que ponían como opciones las respuestas de otras preguntas. Solo se usan si un capítulo queda con menos de cinco.
- Por qué: Ariel confirmó el alza para el 1 de enero y ya lo anuncia en redes; la página debe decir lo mismo. En los cuestionarios la respuesta se adivinaba por el tema.
- Cómo: herramientas/inicio/aviso.py y herramientas/car/arma42.py. La copia comprimida de cada motor se regenera.
- Falta: opciones en que la correcta es la más larga y preguntas con cuatro opciones en Procuraduría, Docentes y ESE 2.

## 2026-12-23 (74) · CAR: preguntas sin pistas y con tres opciones (cartilla.enc)
- Qué: en las 659 preguntas distintas de CAR la correcta ya no es la opción más larga (256 lo eran) y todas tienen tres opciones (249 tenían cuatro). En el cuestionario de cada capítulo se quitan las preguntas armadas de forma automática con las fichas: ponían como opciones las respuestas de otras preguntas, con su explicación. Donde hay menos de diez preguntas, el texto dice cuántas son.
- Por qué: la respuesta se podía adivinar por el largo o por el tema, y la prueba real trae tres opciones parecidas.
- Cómo: herramientas/car/arma41.py. El banco de contenidos no se guarda en el repositorio. No cambian los enunciados, las explicaciones ni el orden de las preguntas, así que el avance se conserva.
- Falta: los otros concursos usan el mismo generador de fichas en sus cuestionarios; hay que revisarlos.

## 2026-12-23 (73) · CAR: capítulos para conductores y servicios generales (cartilla.enc)
- Qué: dos capítulos nuevos en el nivel asistencial. «El oficio del conductor»: 6 lecciones y 17 preguntas. «Servicios generales y apoyo logístico»: 5 lecciones y 14 preguntas. Cada uno aparece como tema de la convocatoria en los empleos que tienen esas funciones y como recomendado en los cercanos. En esos empleos, el núcleo «Herramientas del puesto» sube al segundo lugar.
- Por qué: estos empleos solo tenían una lección propia (el PESV), y ya hay clientes comprando CAR.
- Cómo: herramientas/car/arma40.py y la lista de empleos según las funciones de su manual. El texto de las lecciones no se guarda en el repositorio. Son capítulos aparte para no mover el avance guardado de los demás. Tres opciones por pregunta y la correcta nunca es la más larga.
- Falta: lección para quien maneja lancha y las 256 preguntas viejas en que la correcta es la más larga.

## 2026-12-23 (72) · Quiénes somos pasa a /guias/quienes-somos (sitio.pak)
- Qué: la página nueva se mueve de la raíz a guias/quienes-somos.html y se corrigen el enlace del inicio, el canonical y sitemap.xml.
- Por qué: en la raíz daba 404. El actualizador del servidor solo instala páginas nuevas en guias/ y concursos/ (ya estaba anotado en este historial).

## 2026-12-23 (71) · Inicio nuevo: fondos claros y la mitad de largo (sitio.pak)
- Qué: index.html pasa de 24 a unas 12 pantallas de celular. Orden: buscador, los cuatro concursos con precio, cuatro pasos, la cartilla por dentro, lo que se usa sin pagar, testimonios y quiénes somos, precios, preguntas y avisos. Las diez franjas oscuras quedan claras. Página nueva /quienes-somos con misión, visión, valores y compromiso.
- Qué se corrigió: Docentes ya tiene su lugar en el inicio; ESE 2 muestra técnico y profesional, que ya se venden; se quita la DIAN del inicio, porque ese concurso terminó; el simulacro gratis dice 30 preguntas; se quita el aviso «31 dic, última fecha de los precios 2026»; se quita un testimonio que sonaba a promesa. El saludo de Rocky y el botón de compartir esperan a que la persona baje, para no tapar el buscador. En términos y privacidad el pie se leía oscuro sobre oscuro.
- Por qué: Ariel vio la página muy oscura y pidió revisarla completa; los concursos aparecían después de 13 pantallas y el precio en la 18. Aprobó la propuesta.
- Cómo: herramientas/inicio (claro.py, nuevo.py, fin.py y prueba.py). El menú no cambia, porque es el mismo de todo el sitio. Se conservan las anclas #como, #precio, #guias y #preguntas que usan las demás páginas. Probado a 320, 390, 768 y 1366 px, en claro y oscuro, con el buscador y el recorrido.

## 2026-12-23 (70) · CAR: cada cliente ve las reglas de su corporación (cartilla.enc)
- Qué: la lección «Las reglas del proceso de…» y la primera lección de «Cómo es la prueba» muestran el acuerdo, el proceso, los empleos y las vacantes de la corporación del cliente (33 corporaciones), con enlace al PDF de la CNSC, y resaltan su nivel y su caso (vacante reservada o conductor mecánico). Se quitan las menciones a Corpoboyacá de cuatro explicaciones y se cambian dos preguntas propias de esa entidad. Las tablas de CAR ya no parten palabras en el celular. Fecha de revisión del aplazamiento: 23 de diciembre de 2026.
- Por qué: una clienta de Corpoguajira preguntó por qué su cartilla hablaba de Corpoboyacá.
- Cómo: herramientas/car/corp_reglas.py genera car_reglas.js (corpFix se ejecuta antes de portada, capítulo, lección y curso); arma39.py aplica los textos y regenera br-car. La oferta sale de SIMO y suma 1.832 vacantes; coincide con los acuerdos 223 (Corpoboyacá) y 221 (Cornare). Los pesos de las pruebas se confirmaron en los acuerdos 185, 192, 208 y 211. Probado con 110 empleos de las 33 corporaciones.
- Qué falta: confirmar el 45 % de la prueba de ejecución en un acuerdo de CAR (el 185 da 30 % y 25 %; el 45 % se tomó de otros procesos de la CNSC).

## 2026-12-23 (69) · CAR: portada por núcleos y ruta por cada empleo (cartilla.enc)
- Qué: la portada y «Mis lecciones» de CAR toman el formato de Procuraduría: hasta 8 núcleos con franja de color, capítulos numerados dentro de cada núcleo, primero los que pide el empleo, y un cuadro «Tu cargo en N núcleos» con las áreas del cargo. Los 1.389 empleos se clasifican en 28 áreas según el propósito, las funciones y los conocimientos de su manual, y esas áreas suman capítulos a «Tema de tu convocatoria». El capítulo de presupuesto y contratación (n-fin) entra al nivel asistencial, solo para los empleos que lo necesitan.
- Por qué: ya hay clientes comprando CAR y Ariel pidió estructurar la cartilla por cada cargo. La portada numeraba los capítulos en desorden y al menos 40 empleos recibían muy pocas lecciones propias.
- Cómo: herramientas/car (fam.py, ruta.py, car_nuc.js, car_ruta.js, arma_car.py). El código se inserta antes de window.CARRUN en s-car y se regenera br-car. No se mueven lecciones ni preguntas, así que el avance guardado se conserva. Probado en el navegador con los 1.389 empleos.
- Qué falta: en 256 de 628 preguntas la correcta es la opción más larga; 250 tienen cuatro opciones; 265 no traen caso. Ampliar planeación, control interno, transparencia, disciplinario, talento humano, conducción, seguridad en el trabajo y servicios generales. Lecciones de cobro coactivo, laboratorio, cartografía y almacén. Reglas de cada corporación (hoy solo las de Corpoboyacá).

## 2026-12-23 (68) · Menú oscuro: el logo va sin recuadro blanco (php.pak)
- Qué: en acceso/api.php (estilos del menú azul oscuro de guías, noticias y cargos) se quita el bloque blanco detrás del logo y se usa la versión del logo para fondo oscuro. Entre 641 y 819 px el logo mide 124x35 y ya no se aplasta a 36 px.
- Por qué: con el logo nuevo el recuadro blanco se veía muy grande y, en modo oscuro, las letras claras se perdían sobre él.
- Cómo: tres reglas de CSS. Probado a 320, 360, 390, 660, 768, 1024 y 1366 px, sin desbordes.
- Qué falta: entre 641 y unos 700 px los botones bajan a una segunda línea.

## 2026-12-23 (67) · Logo nuevo en la cartilla y en 30 piezas de publicidad (cartilla.enc)
- Qué: logo nuevo de Concursos del Estado (edificio, documento y visto bueno, con letra Plus Jakarta Sans ExtraBold) en el menú, la portada y el acceso de la cartilla. Las 30 piezas del 22 al 31 de diciembre salen con ese logo, más grande y con más espacio respecto al nombre del concurso. En 14 de ellas el botón «Empieza gratis» pasa a «Simulacro gratis».
- Por qué: el logo anterior se veía muy pequeño y en el celular salía sin el nombre. Ariel aprobó el diseño el 23 de diciembre y pidió que no quedara pegado a las otras letras. También pidió no decir «gratis» sin aclarar a qué.
- Cómo: herramientas/logo/lk.py dibuja el logo en vector (claro, oscuro o con variables para el modo oscuro). En pub-data solo cambian las imágenes; los textos son los mismos.
- Qué falta: las piezas de enero deben usar lk.lockup().

## 2026-12-23 (66) · Logo nuevo en todo el sitio, los paneles y los correos (sitio.pak y php.pak)
- Qué: logo nuevo en el menú de las 1.047 páginas (ahora el nombre también se ve en el celular), favicon.svg, 48 tarjetas para compartir (og-*.png), portadas de los ebooks, firma de correo, acceso de clientes, panel del cliente, administración y encabezado de los correos (og-logo-correo.png, nuevo). En index.html, «Empieza gratis» pasa a «Haz el simulacro gratis» y «Empezar gratis →» a «Ver qué es gratis →».
- Por qué: Ariel aprobó el rediseño y pidió publicarlo en todo el sitio; además, pidió decir siempre qué es gratis.
- Cómo: herramientas/logo: lk.py (logo en vector), sitio.py (reemplazo en el menú), php_cambia.py (paneles y correo) y og.py (tarjetas). El menú se probó a 320, 360, 390, 768, 1024 y 1366 px, en claro y oscuro.
- Qué falta: og-simulacro, og-ebook-gratis, og-ebook-comp y og-correo-pgn-ultima-hora, el póster del video, las miniaturas dentro de algunas tarjetas y el interior de los ebooks siguen con el logo anterior.


## 2026-12-22 (64) · Inicio: fechas vencidas del recuadro de Procuraduría (sitio.pak)
- Qué: en index.html, el recuadro «Concurso Procuraduría 2026» tenía cuatro fechas de noviembre ya pasadas (17, 20, 27 y 30). Quedan dos: 31 dic, última fecha de los precios 2026; y 17 abr 2027, prueba escrita, fecha tentativa que anunció el procurador general, sin confirmar.
- Por qué: decía «20 nov» como última fecha de los valores promocionales y a los clientes se les informa 31 de diciembre. Ariel confirmó que los precios actuales van hasta el 31 de diciembre de 2026.
- Cómo: un solo reemplazo de texto; los demás archivos del paquete son idénticos.
- Qué falta: el 1 de enero hay que quitar la línea del 31 de diciembre y poner los precios 2027, que Ariel aún no ha definido (referencia: salario mínimo 2027 +10,1 %; IPC anual de noviembre 6,62 %).

## 2026-12-22 (63) · Publicidad: 18 piezas nuevas del 22 al 27 de diciembre (cartilla.enc)
- Qué: se reemplazan todas las publicaciones de la semana del 21 al 27 de diciembre por 18 nuevas, tres por día del 22 al 27 (Procuraduría, CAR o ESE 2, y Docentes), con imagen cuadrada, vertical y textos para todas las redes. La semana del 28 al 31 no cambia.
- Por qué: Ariel pidió piezas nuevas para esos días y quitar los temas obvios (por ejemplo, qué es una ESE). Los temas ahora son figuras que se confunden en una prueba y casos con datos que distraen.
- Cómo: solo cambia el JSON de pub-data; el resto de la cartilla es idéntico. Copia de la semana anterior en cart/publicidad-semana-21dic-v1.json. Generadores en herramientas/redes-2026-12-22/semana1b (local).
- Qué falta: la explicación de los cuatro casos (22, 23, 24 y 25) se publica a las 9:00 p. m. desde la pestaña Respuesta a comentarios. Sigue pendiente confirmar que el precio cambia el 1 de enero (piezas del 28 al 31).

## 2026-12-22 (62) · Publicidad: semana del 25 al 31 de diciembre y pestañas nuevas (cartilla.enc)
- Qué: entran 19 publicaciones de Procuraduría, CAR, ESE 2 y Docentes (del 25 al 31 de diciembre) y se quitan las anteriores al 22 de diciembre. Se conservan las 8 del 22 y 23. La ventana de cada publicación tiene tres pestañas nuevas: Primer comentario, Instagram, y TikTok y Reels.
- Por qué: Ariel pidió renovar la sección, tres publicaciones por día de concursos distintos y textos para todas las redes. Las tarjetas de Navidad no le gustaron y pidió publicar sin ellas; por eso el 24 queda sin piezas y el 25 con una.
- Cómo: solo cambia el JSON de pub-data y las pestañas de publicidad(); el resto de la cartilla es idéntico. Copia de las 120 anteriores en cart/publicidad-anterior-2026-12-22.json. Generadores en herramientas/redes-2026-12-22/semana1 (local).
- Qué falta: las piezas del 28 al 31 dicen que el precio 2026 termina el 31 de diciembre; si el precio no cambia el 1 de enero hay que quitarlas antes del 28. El día anterior, revisar en la CNSC que las inscripciones de CAR sigan aplazadas (pieza del 30). Faltan los videos del 26 y 29 y las piezas del 1 al 15 de enero.

## 2026-12-22 (61) · El avance de una cuenta ya no pasa a otra en el mismo navegador (php.pak + cartilla.enc)
- Qué: el avance guardado en el navegador queda marcado con su cuenta (ce-sync-own). Si entra otra, lo anterior se aparta (ce-bak-<cuenta>) y se carga solo lo que esa cuenta tiene en el servidor. En un equipo del administrador (cookie ce_nc), la cuenta de un cliente se abre en «Modo revisión»: se ve el avance y no se guarda nada.
- Por qué: al abrir la cuenta de un cliente, el avance que había en el navegador del administrador se unía con el del cliente y se subía a su cuenta. Ariel pidió que el avance del cliente solo cambie cuando el cliente estudia, y dijo «Publica».
- Cómo: CE_SYNC en la cartilla (dueño del avance, envía w = últimos 6 de la huella); api.php op sync rechaza (401) si w no es la cuenta abierta e ignora lo enviado en modo revisión; lib.php ce_revision(): las cuentas con el correo del administrador sí guardan; index.php envía «rev» y marca el ingreso nuevo (ce-sync-new). Probado en copia local con dos cuentas de ejemplo: 8 casos, sin mezcla.
- Qué falta: no limpia lo que ya se mezcló antes de hoy; Ariel debe decir qué cuentas abrió. El curso de abogados (ce_abog_v1) guarda su avance aparte y todavía no marca el dueño en el navegador; en modo revisión el servidor tampoco lo guarda.

## 2026-12-22 (60) · Ingreso con código: reintento automático cuando el hosting bloquea (php.pak)
- Qué: en acceso/index.php, si el envío a /acceso/api.php recibe 409 o 406 sin JSON (filtro antibots de HostGator), la página lo reintenta hasta 6 veces antes de mostrar «No se pudo verificar».
- Por qué: los clientes no podían entrar con su código. El 22 de diciembre, 6 de 10 envíos de prueba recibieron 409 con document.cookie="humans_21909=1". Los códigos y las cuentas estaban bien. Ariel dijo «Publica».
- Cómo: envoltura de window.fetch solo en la página de ingreso y solo para /acceso/api.php. No cambia códigos, cuentas, límites de equipos ni de intentos. Probado con bloqueos simulados: entra tras 3 bloqueos, avisa si bloquea siempre y hace un solo envío cuando todo va normal.
- Qué falta: que HostGator excluya /acceso/ y /suscribir.php de esa regla (es la solución de fondo; la pide Ariel). Este arreglo no cubre los formularios de otras páginas ni el aviso de Wompi.

## 2026-12-21 (59) · Docentes: la respuesta correcta ya no se delata por ser la más corta (cartilla.enc)
- Qué: en 460 preguntas distintas de Docentes se completó la respuesta correcta cuando era 7 letras o más corta que todas las demás. En otras 10 opciones se terminó la frase, que estaba cortada. No cambia cuál es la correcta.
- Por qué: una respuesta mucho más corta que las otras se reconoce sin estudiar. Dijo «Publica».
- Cómo: edición solo de la opción correcta, en el mismo lugar y con el mismo _o, para no mover el avance guardado. Archivos fuera del repo (contenido pago): cart/cortas.json, ec.txt, f3.json, f3.txt, ap_c.py. Verificado: las 3.260 preguntas comparadas (solo cambia una opción por pregunta ajustada), la correcta es la más larga solo en 9 respuestas numéricas y Chromium sin errores en los 23 cargos.
- Qué falta: en 521 preguntas la correcta sigue siendo la más corta, pero por 7 letras o menos; casi no se nota.

## 2026-12-21 (58) · Docentes: fuera las frases de relleno que delataban las opciones falsas (cartilla.enc)
- Qué: en 196 preguntas distintas de Docentes se quitaron frases de relleno de las opciones, como «(varios compañeros lo ven razonable)» o «porque así lo sugirieron varios colegas del área», y se pusieron razones propias de cada caso. En varias se acortó también la respuesta correcta, sin cambiar cuál es.
- Por qué: esas frases aparecían solo en opciones falsas, así que permitían descartarlas sin estudiar. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Archivos fuera del repo (contenido pago): cart/relleno.json, relleno2.json, ed_r.txt, ed_f2.txt, ap_r.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, las 3.260 preguntas comparadas (solo cambian las opciones ajustadas), ninguna frase de relleno restante y Chromium sin errores en los 23 cargos.
- Qué falta: emparejar las preguntas donde la correcta es la opción más corta (945; en 554 la diferencia es de 6 letras o más).

## 2026-12-21 (57) · Docentes: la respuesta correcta ya no es la opción más larga en las preguntas anteriores (cartilla.enc)
- Qué: se ajustó el texto de las opciones en 465 preguntas de Docentes donde la correcta era la más larga. En unas se acortó la correcta y en otras se completó una opción falsa. No cambian la pregunta, el caso ni la respuesta. En 7 de ellas también se quitaron frases de relleno entre paréntesis.
- Por qué: regla de Claudia: la correcta nunca puede ser la opción más larga, porque delata la respuesta. Quedan 9, todas con respuestas numéricas. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Archivos fuera del repo (contenido pago): cart/largas.json, ed.txt, ap.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, las 3.260 preguntas comparadas antes y después (solo cambian las opciones ajustadas) y Chromium sin errores en los 23 cargos.
- Qué falta: quitar las frases de relleno entre paréntesis en unas 140 preguntas anteriores, donde marcan opciones falsas, y emparejar las preguntas donde la correcta es la más corta.

## 2026-12-21 (56) · Docentes: casos de Psicotécnica y del manual, reescritos más largos y casuísticos (cartilla.enc)
- Qué: 48 preguntas agregadas hoy se reemplazan por 16 casos largos con 3 preguntas cada uno: 8 de Psicotécnica (cc, disc psico, todos los cargos) y 8 del manual de funciones (manual, filtrados por cargo). Con esto quedan reescritas las 407 preguntas agregadas hoy.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la novena y última tanda. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar, con el mismo _o y el mismo cargo asignado, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t26a_ps.py, t26b_mn.py, inj_base.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en los 23 cargos.
- Qué falta: en las preguntas anteriores a hoy la respuesta correcta todavía es a veces la opción más larga (147 de 887 en Rector, 193 de 996 en Primaria, 156 de 890 en Matemáticas) o la más corta; hay que emparejar el largo.

## 2026-12-21 (55) · Docentes: los 25 casos de Artes, reescritos más largos y casuísticos (cartilla.enc)
- Qué: las 75 preguntas de caso de Educación artística agregadas hoy (esp-art) se reemplazan por 25 casos largos con 3 preguntas cada uno: 12 de Danzas, 8 de Música y 5 de Artes escénicas, con datos de relleno y opciones de largo parejo. Artes plásticas no cambia.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la octava tanda. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t25a_dan.py, t25b_mt.py, t25_art.py, inj_gen.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en las cuatro disciplinas; cada una ve solo sus casos.
- Qué falta: el mismo formato en Psicotécnica y manual.

## 2026-12-21 (54) · Docentes: los 10 casos de Contexto rural y diferencial, reescritos más largos y casuísticos (cartilla.enc)
- Qué: las 30 preguntas del capítulo de contexto rural, territorial y diferencial (ctx), que ven todos los cargos, se reemplazan por 10 casos largos con 3 preguntas cada uno, con situación propia, datos de relleno y opciones de largo parejo.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la séptima tanda. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Ley 70 de 1993, Decreto 1122 de 1998, Ley 1732 de 2014 y Circular 16 de 2018 comparados con fuentes oficiales. Textos fuera del repo (contenido pago): cart/t24_ctx.py, inj_ctx.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en 8 cargos.
- Qué falta: el mismo formato en Artes, Psicotécnica y manual.

## 2026-12-21 (53) · Docentes: casos de Orientador y de gobierno escolar, reescritos más largos y casuísticos (cartilla.enc)
- Qué: 35 preguntas agregadas hoy se reemplazan por 12 casos largos: 8 de Docente orientador (esp-ori, 24 preguntas) y 4 de gobierno escolar para directivos (nor-dir, 11 preguntas). Las 5 preguntas sueltas de memoria sobre los consejos quedan dentro de casos.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la sexta tanda. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Artículos 143 a 145 de la Ley 115 de 1994 y 1 de la Ley 1566 de 2012 comparados con fuentes oficiales. Textos fuera del repo (contenido pago): cart/t23a_ori.py, t23b_nor.py, inj_gen.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en Orientador, Rector, Coordinador y Director rural.
- Qué falta: el mismo formato en contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (52) · Docentes: casos de Preescolar y de evaluación en Primaria, reescritos más largos y casuísticos (cartilla.enc)
- Qué: 45 preguntas agregadas hoy se reemplazan por 15 casos largos con 3 preguntas cada uno: 8 de Preescolar (esp-pre), 3 de normas de Preescolar (esp-fpre) y 4 de evaluación y promoción en Primaria (esp-fpri). Las 6 preguntas sueltas de memoria sobre los Decretos 2247 y 1290 quedan dentro de casos.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la quinta tanda. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Artículos 7, 8 y 10 del Decreto 2247 de 1997 y 5 a 8 del Decreto 1290 de 2009 comparados con fuentes oficiales. Textos fuera del repo (contenido pago): cart/t22a_pre.py, t22b_fpre.py, t22c_fpri.py, inj_gen.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en Docente de preescolar y Docente de primaria.
- Qué falta: el mismo formato en Orientador, gobierno escolar, contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (51) · Docentes: los 12 casos de Primaria, reescritos más largos y casuísticos (cartilla.enc)
- Qué: las 36 preguntas de caso de Docente de primaria agregadas hoy (esp-prim) se reemplazan por 12 casos largos con 3 preguntas cada uno, con situación propia, datos de relleno y opciones de largo parejo. En el caso del niño que se aburre se retira la cita del Decreto 1421 de 2017 (discapacidad) y se cita la Ley 115 de 1994 para las capacidades excepcionales.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la cuarta tanda, después de Rector, Coordinador y Director rural. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t21_pri.py, inj_gen.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, 62 preguntas en el capítulo y Chromium sin errores en Docente de primaria.
- Qué falta: el mismo formato en Preescolar, Orientador, gobierno escolar, contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (50) · Docentes: los 16 casos de Director rural, más largos y casuísticos, y quiz de capítulo con los casos en orden (cartilla.enc)
- Qué: las 48 preguntas de caso de Director rural agregadas hoy (esp-dru) se reemplazan por 16 casos largos con 3 preguntas cada uno, con situación propia, datos de relleno y opciones de largo parejo. Además, en el quiz de capítulo de Docentes las preguntas de un mismo caso salen juntas y en orden.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la tercera tanda, después de Rector y Coordinador. El quiz barajaba las preguntas sueltas, así que la tercera de un caso podía salir antes que la primera y contar cómo seguía la historia. Dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. QUIZ recibe la opción casos (solo la pasa s-doc, con br-doc igual) y chBank de s-doc ya no baraja ni recorta a 100. Los demás concursos no cambian; el simulacro ya agrupaba los casos. Textos fuera del repo (contenido pago): cart/t20a.py, t20b.py, inj_gen.py, quiz_t20.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, 200 intentos en cada uno de cuatro quices sin casos desordenados y Chromium sin errores en Director rural.
- Qué falta: el mismo formato en Primaria, Preescolar, Orientador, gobierno escolar, contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (49) · Docentes: los 15 casos de Coordinador, reescritos más largos y casuísticos (cartilla.enc)
- Qué: las 45 preguntas de caso de Coordinador agregadas hoy (esp-coo) se reemplazan por 15 casos largos con 3 preguntas cada uno; cada pregunta trae su propia situación, datos de relleno, opciones falsas creíbles y opciones de largo parejo.
- Por qué: Claudia pidió preguntas más largas y casuísticas; es la segunda tanda, después de Rector. Aprobó el formato y dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t19_coo.py, inj_gen.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, 66 preguntas en el capítulo y Chromium sin errores en Coordinador.
- Qué falta: el mismo formato en Director rural, Primaria, Preescolar, Orientador, gobierno escolar, contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (48) · Docentes: los 15 casos de Rector, reescritos más largos y casuísticos (cartilla.enc)
- Qué: las 45 preguntas de caso de Rector agregadas hoy (esp-rec) se reemplazan por 15 casos largos con 3 preguntas cada uno. Cada pregunta trae su propia situación y datos de relleno; las opciones falsas son decisiones creíbles y las cuatro opciones tienen un largo parejo.
- Por qué: Claudia vio que las preguntas eran muy cortas y pidió hacerlas más largas y casuísticas; además, la respuesta correcta había quedado con frecuencia como la opción más corta, lo que la delataba. Aprobó el formato y dijo «Publica».
- Cómo: reemplazo en el mismo lugar y con el mismo _o, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t18_rec.py, inj_t18.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, 64 preguntas en el capítulo y Chromium sin errores en Rector.
- Qué falta: aplicar el mismo formato a Coordinador, Director rural, Primaria, Preescolar, Orientador, gobierno escolar, contexto rural, Artes, Psicotécnica y manual.

## 2026-12-21 (47) · Docentes: corrección de normas citadas (cartilla.enc)
- Qué: en la lección y los casos de situaciones administrativas de Rector, la licencia por luto se cita con la Ley 1635 de 2013 (servidores públicos) en lugar de la Ley 1280 de 2009 (sector privado), y las 18 semanas de maternidad con la Ley 1822 de 2017, que la Ley 2114 de 2021 mantuvo. Se completan los arts. 5 y 7 del Decreto 1290 de 2009, se ajustan coma y numeración de los arts. 10 y 14 del Decreto 2247 de 1997 y se rotulan como fragmento los arts. 142 y 145 de la Ley 115.
- Por qué: las citas se habían escrito de memoria; al cotejarlas con el Gestor Normativo de Función Pública y otras fuentes oficiales aparecieron estos errores. Las respuestas correctas de las preguntas no cambian. Claudia dijo «Publica».
- Cómo: cart/fix_t17.py sobre la versión publicada. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en Rector, Preescolar y Primaria.
- Qué falta: en 199 de las 407 preguntas agregadas hoy la respuesta correcta es la opción más corta; hay que emparejar el largo de las opciones y hacer más creíbles las falsas.

## 2026-12-21 (46) · Docentes: lecciones nuevas de artes, más casos de psicotécnica y del manual (cartilla.enc)
- Qué: 2 lecciones nuevas por disciplina artística (Música: lenguaje musical y músicas de Colombia; Danzas: elementos de la danza y danzas por regiones con creación coreográfica; Artes escénicas: elementos del teatro y del juego al montaje con teatro foro; Artes plásticas: lenguaje visual y técnicas, materiales seguros y arte colombiano), con mapa o flujo, glosario y resumen; cada disciplina pasa de 4 a 6 lecciones. Psicotécnica y entrevista: de 16 a 40 preguntas (casos de actitudes y motivaciones frente al cargo). Capítulo del manual: de 8 a 26 preguntas para docentes de aula y a 17 para orientador y directivos, filtradas por cargo (funciones que no se pueden asignar, títulos habilitantes, convalidación, experiencia de directivos y evaluación de desempeño). Letrero «Nuevo».
- Por qué: Claudia eligió seguir con artes (solo 4 lecciones por disciplina) y con psicotécnica y manual (pocas preguntas). Aprobó la maqueta y dijo «Publica».
- Cómo: lecciones al final de esp-art con campo disc (el capítulo de cada arte las toma por ese campo); preguntas nuevas en cc (disc psico) y en manual (cg por familia de cargo). Lecciones agregadas al final de cada capítulo ya publicado para no mover el avance guardado. La correcta nunca es la más larga (comprobado con un programa). Textos fuera del repo (contenido pago): cart/t16_lec.py, t16_q.py, inject_t16.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en cinco cargos.

## 2026-12-21 (45) · Procuraduría: el 17 de abril de 2027 queda como fecha tentativa, aún no confirmada (sitio.pak)
- Qué: la noticia de la prueba escrita (título, descripción, H1, entrada, lista, resumen para copiar, datos estructurados e imagen para compartir), el índice de noticias, procuraduria.html, el curso Procuraduría 2026 (plan de estudio y pregunta frecuente) y la noticia de la lista definitiva dicen ahora que el 17 de abril de 2027 es una fecha tentativa anunciada por el procurador, aún no confirmada. El conteo de «unas 19 semanas» queda condicionado a que la fecha se mantenga.
- Por qué: Claudia pidió que de aquí en adelante todas las publicaciones de Procuraduría presenten el 17 de abril como fecha tentativa dicha por el procurador general, porque no está confirmada. Dijo «publica».
- Cómo: herramientas/noticias/og-procuraduria-prueba-17-abril.html actualizado y PNG regenerado; textos cambiados con cart/pgnfecha/fix.py sobre el sitio.pak vigente (cada archivo verificado idéntico a la base antes de reemplazar); firma del paquete verificada. La URL de la noticia no cambia.

## 2026-12-21 (44) · Docentes: aspecto de Procuraduría, capítulo de contexto rural y preguntas de artes (cartilla.enc)
- Qué: la portada de Docentes toma el aspecto de Procuraduría: franja de color de ancho completo por núcleo (concurso, tu cargo, prueba de aptitudes, psicotécnica y entrevista, normas), franja «Tu cargo en cinco núcleos» y numeración de capítulos que reinicia en cada núcleo. Nuevo capítulo «Competencias pedagógicas: contexto rural, territorial y diferencial» dentro de la prueba de aptitudes, para todos los cargos: 3 lecciones (lo que pide el Decreto 1814; enseñar en la escuela rural; grupos étnicos, Cátedra de Estudios Afrocolombianos y lengua materna) y 30 preguntas de caso. Artes: Danzas de 5 a 41 preguntas, Música de 11 a 35 y Artes escénicas de 15 a 30, asignadas a cada disciplina. Todo con letrero «Nuevo».
- Por qué: Claudia señaló que faltaba el aspecto de Procuraduría en los separadores de capítulo y aprobó completar contexto rural (exigido por el Decreto 1814) y las disciplinas de artes con pocas preguntas. Aprobó la maqueta y dijo «publica».
- Cómo: el bloque ctx se agrega a DOCDATA y el capítulo pd-ctx entra a la ruta por DOCREORG (fuente común a todos los niveles); las preguntas nuevas de artes llevan el campo disc para asignarlas a su disciplina. Estilo y numeración en paintDoc (s-doc y br-doc regenerado). La correcta nunca es la más larga (comprobado con un programa). Textos fuera del repo (contenido pago): cart/t15_lec.py, t15_qx.py, t15_qa.py, inject_t15.py, reorg/. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium sin errores en ocho cargos; el avance guardado se conserva.

## 2026-12-21 (43) · Docentes: reorganización completa por la estructura de la prueba y por cargo (cartilla.enc)
- Qué: la ruta de Docentes se arma ahora en cinco grupos, como Procuraduría: (1) Conoce tu concurso (reglas y pesos; antecedentes, entrevista y nombramiento); (2) Tu cargo según el manual de funciones (manual, requisitos y títulos; funciones y competencias funcionales intercaladas por área de gestión); (3) Prueba de aptitudes y competencias básicas, en el orden de sus componentes: lectura crítica, razonamiento cuantitativo, competencias blandas, saber del cargo y competencias pedagógicas (evaluar para aprender; convivencia e inclusión); (4) Psicotécnica y entrevista; (5) Normas del docente. Lecciones de cada capítulo en orden temático (referentes, contenido, didáctica y evaluación, práctica de aula). Ciencias naturales se divide en base común, biología, física y química, y artística en base común más música, danzas, artes escénicas y artes plásticas: cada docente ve solo su disciplina según su cargo; las preguntas de esas áreas se asignaron por disciplina. Etiquetas de capítulo por componente (Aptitudes, Saber disciplinar, Pedagogía, etc.) en vez de «Lo esencial de tu cargo». El plan semanal y «Mis lecciones» cuentan ya todas las lecciones de la ruta (antes dejaban fuera aptitudes y pedagogía). Se quita la lección duplicada del Decreto 1290 que estaba en funciones de primaria.
- Por qué: Claudia vio Docentes desordenada frente a Procuraduría (aptitudes y pedagogía como «recomendados», un capítulo de área enorme y desordenado, cinco capítulos del cargo que se repetían) y pidió reorganizar con contenido específico por cargo según el manual de funciones. Dijo «reorganiza y publica».
- Cómo: los datos no se duplican; window.DOCREORG (en d-doc-dir) define cada capítulo con referencias a las lecciones y preguntas existentes, y el visor (s-doc y br-doc regenerado) arma los capítulos con esa lista. El avance guardado se traslada solo: cada lección nueva se cruza con la clave que tenía antes para ese cargo, una sola vez por capítulo (mig3), y también puntajes de quiz y la última lección. Las marcas de fichas conservan su orden. Verificado: los 23 cargos sin errores de JS, 5 grupos y totales del plan iguales al contador; prueba de migración con avance al azar en seis cargos: no se pierde ninguna lección que el cargo siga viendo.

## 2026-12-21 (42) · Docentes: bloques de normas de primaria, preescolar y directivos con 3 lecciones y 32 preguntas (cartilla.enc)
- Qué: Funciones de primaria (esp-fpri): lección del Decreto 1290 de 2009 (escala nacional, promoción, promoción anticipada, SIEE y reclamaciones) y de 3 a 15 preguntas. Funciones de preescolar (esp-fpre): lección del Decreto 2247 de 1997 (grados, principios, no reprobación y evaluación cualitativa) y de 8 a 17 preguntas. Gestión directiva (nor-dir): lección de gobierno escolar (Ley 115, arts. 142 a 145) y de 8 a 19 preguntas. Letrero «Nuevo» y CE_NUEVOS.
- Por qué: eran los bloques de normas con menos preguntas; completan el plan para que Docentes quede tan robusta como Procuraduría. Claudia aprobó la maqueta y dijo «publica».
- Cómo: artículos citados textualmente en cursiva; casos y preguntas sueltas originales; la correcta nunca es la más larga (comprobado con un programa). Contenido al final de cada bloque con _o nuevos. Textos fuera del repo (contenido pago): cart/t13_lec.py, t13_q.py, inject_t13.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px sin errores de JS.

## 2026-12-21 (41) · Docentes: primaria, preescolar, orientador y director rural con 6 lecciones y 96 casos nuevos (cartilla.enc)
- Qué: al final de los bloques se agregan lecciones con mapa conceptual o flujo, glosario y resumen para el examen, preguntas de caso en grupos de 3, conceptos, letrero «Nuevo» y CE_NUEVOS. Primaria (esp-prim): de 7 a 9 lecciones y de 26 a 62 preguntas (teorías del aprendizaje: Piaget, Vygotsky, Ausubel y Bruner; planear una clase con DBA, propósito, momentos y evidencias). Preescolar (esp-pre): de 9 a 11 lecciones y de 50 a 74 preguntas (transiciones armónicas; atención integral, Ley 1804 y señales de alerta). Orientador (esp-ori): de 3 a 5 lecciones y de 67 a 91 preguntas (orientación socio-ocupacional y proyecto de vida; prevención de consumo y educación para la sexualidad). Director rural (esp-dru): de 53 a 65 preguntas.
- Por qué: sexta tanda del plan para que Docentes quede tan robusta como Procuraduría; primaria era el cargo con menos preguntas propias y faltaban los temas transversales de teorías del aprendizaje y planeación. Claudia aprobó la maqueta y dijo «publica».
- Cómo: casos originales con contexto de Boyacá; la correcta nunca es la más larga (comprobado con un programa). Lecciones y preguntas al final de cada bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t12_lec.py, t12_qp.py, t12_qe.py, t12_qo.py, t12_qd.py, inject_t12.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px con los cuatro cargos sin errores de JS.
- Qué falta: Artes y repaso general de los bloques compartidos.

## 2026-12-21 (40) · Docentes: directivos (rector, coordinador y director rural) con 6 lecciones y 126 casos nuevos (cartilla.enc)
- Qué: al final de los bloques de directivos se agregan 2 lecciones por cargo con mapa conceptual o flujo, glosario y resumen para el examen, preguntas de caso en grupos de 3, conceptos con definición, letrero «Nuevo» y CE_NUEVOS. Rector (esp-rec): de 11 a 13 lecciones y de 19 a 64 preguntas (situaciones administrativas del personal; gestión del riesgo escolar). Coordinador (esp-coo): de 12 a 14 lecciones y de 21 a 66 preguntas (observación de aula y retroalimentación; conflictos entre docentes y clima institucional). Director rural (esp-dru): de 10 a 12 lecciones y de 17 a 53 preguntas (multigrado y modelos flexibles; permanencia rural, trabajo infantil y PEER).
- Por qué: quinta tanda del plan para que Docentes quede tan robusta como Procuraduría; los directivos eran los cargos con menos preguntas propias. Claudia aprobó la maqueta y dijo «Publica».
- Cómo: casos originales con contexto de Boyacá; la correcta nunca es la más larga (comprobado con un programa) y su posición está repartida. Lecciones y preguntas al final de cada bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t11_lec.py, t11_qr.py, t11_qc.py, t11_qd.py, inject_t11.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px con los tres cargos sin errores de JS.
- Qué falta: una tanda corta de casos extra para directivos, Artes, orientador, primaria y preescolar y temas pedagógicos transversales.

## 2026-12-21 (39) · Docentes: Matemáticas e Inglés con 6 lecciones y 74 casos nuevos (cartilla.enc)
- Qué: al final de los bloques de secundaria se agregan 3 lecciones por área con mapa conceptual o flujo, glosario y resumen para el examen, preguntas de caso, 12 conceptos con definición por área, letrero «Nuevo» y CE_NUEVOS. Matemáticas (esp-mat): de 22 a 25 lecciones y de 64 a 98 preguntas (divisibilidad y conjuntos numéricos; patrones, progresiones e inecuaciones; estadística crítica, probabilidad condicional, etnomatemática y GeoGebra). Inglés (esp-ing): de 20 a 23 lecciones y de 54 a 94 preguntas, varias en inglés (gramática para el docente; métodos y MCER; habilidades, pronunciación y falsos cognados).
- Por qué: cuarta tanda del plan para que Docentes quede tan robusta como Procuraduría. Claudia aprobó la maqueta y dijo «Publica».
- Cómo: casos originales con contexto de Boyacá; cálculos revisados uno por uno; la correcta nunca es la más larga (comprobado con un programa) y su posición está repartida. Lecciones y preguntas al final de cada bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t10_lec.py, t10_q.py, inject_t10.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px con los dos cargos sin errores de JS.
- Qué falta: Artes, directivos, orientador, primaria y preescolar y temas pedagógicos transversales.

## 2026-12-21 (38) · Docentes: Educación física, Religión, Económicas y Tecnología con 16 lecciones y 240 casos nuevos (cartilla.enc)
- Qué: al final de los bloques de secundaria se agregan 4 lecciones por área con mapa conceptual o flujo, glosario y resumen para el examen, 60 preguntas de caso por área (tres casos compartidos de 3 preguntas en cada una), 16 conceptos con definición por área, letrero «Nuevo» y CE_NUEVOS. Educación física (esp-efi): de 9 a 13 lecciones y de 32 a 92 preguntas. Religión (esp-rel): de 8 a 12 y de 30 a 90. Económicas y políticas (esp-eco): de 8 a 12 y de 31 a 91. Tecnología (esp-tec): de 9 a 13 y de 40 a 100.
- Por qué: tercera tanda del plan para que Docentes quede tan robusta como Procuraduría; estas cuatro áreas tenían entre 30 y 40 preguntas propias. Claudia aprobó la maqueta y dijo «PUBLICA».
- Cómo: casos originales con contexto de Boyacá; la correcta nunca es la más larga (comprobado con un programa en las 240) y su posición está repartida por igual. Lecciones y preguntas al final de cada bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/t9_lec.py, ef_q.py, re_q.py, ec_q.py, te_q.py, inject_t9.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px con los cuatro cargos sin errores de JS.
- Qué falta: Matemáticas, Inglés, Artes, directivos, orientador y temas pedagógicos transversales.

## 2026-12-21 (37) · Docentes: Lengua, Sociales, Filosofía y Ética con lecciones y 240 casos nuevos (cartilla.enc)
- Qué: al final de los bloques de secundaria se agregan lecciones con mapa conceptual o flujo, glosario y resumen para el examen, más 60 preguntas de caso por área, conceptos con definición, letrero «Nuevo» y CE_NUEVOS. Lengua (esp-len): de 21 a 25 lecciones y de 32 a 92 preguntas (géneros y figuras, literatura colombiana y latinoamericana, tipologías y cohesión, argumentación y falacias). Sociales (esp-soc): de 11 a 16 lecciones y de 37 a 97 preguntas (historia de Colombia 1810-1991, Constitución y participación, geografía de Colombia, historia universal, conflicto, víctimas y Cátedra de la Paz). Filosofía (esp-fil): de 9 a 14 lecciones y de 32 a 92 preguntas (antigua, medieval y moderna, contemporánea y latinoamericana, lógica formal, ética y filosofía política). Ética (esp-eti): de 15 a 18 lecciones y de 28 a 88 preguntas (desarrollo moral, teorías éticas aplicadas, derechos humanos, género y diversidad).
- Por qué: segunda tanda del plan para que Docentes quede tan robusta como Procuraduría; estas cuatro áreas tenían alrededor de 30 preguntas propias. Claudia aprobó la maqueta y dijo «publica».
- Cómo: casos originales con datos de relleno y contexto de Boyacá, doce casos compartidos de 3 preguntas; la correcta nunca es la más larga (comprobado con un programa en las 240) y su posición está repartida por igual. Lecciones y preguntas al final de cada bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/lengua_*, sociales_*, filo_*, etica_*, inject_t7.py, inject_t8.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta, y Chromium 400 px con los cargos de Lengua, Sociales, Filosofía, Ética y Física sin errores de JS.
- Qué falta: Educación física, Religión, Económicas y Tecnología (en preparación), luego Matemáticas, Inglés, Artes, directivos, orientador y temas pedagógicos transversales.

## 2026-12-20 (36) · Docentes: Física y Química pasan de 1 a 9 lecciones y de 32 a 92 preguntas cada una (cartilla.enc)
- Qué: en los bloques esp-fis y esp-qui (nivel secundaria) se agregan al final 8 lecciones por disciplina, con mapa conceptual o flujo, ejemplos resueltos, ideas previas, cómo se enseña, glosario y resumen para el examen. Física: cinemática, dinámica, energía y potencia, cantidad de movimiento y gravitación, fluidos, termodinámica, ondas y electromagnetismo. Química: materia, estructura atómica, tabla periódica, enlace, reacciones y redox, estequiometría y gases, soluciones y ácidos y bases, orgánica y ambiental. 60 preguntas de caso nuevas por disciplina (6 casos compartidos), 34 y 32 conceptos con definición, títulos e introducciones actualizados, letrero «Nuevo» y CE_NUEVOS para esp-fis y esp-qui.
- Por qué: el análisis de completitud del 20-dic mostró que Física y Química tenían una sola lección propia y 32 preguntas cada una, lo más débil de toda la cartilla docente. Claudia pidió que Docentes quede tan robusta en estudio como Procuraduría, empezando por estas dos áreas, y aprobó la maqueta.
- Cómo: casos originales con datos de relleno y contexto de Boyacá; cálculos revisados uno por uno; la correcta nunca es la más larga (comprobado con un programa; solo en tres preguntas numéricas las cuatro opciones miden igual) y su posición está repartida por igual entre A, B, C y D. Lecciones y preguntas al final del bloque con _o nuevos, para no mover el avance guardado. Textos fuera del repo (contenido pago): cart/fisica_lec.py, fisica_q.py, quimica_lec.py, quimica_q.py, inject_t6.py. Verificado: base idéntica a la publicada, ida y vuelta del cifrado correcta y Chromium 400 px con los cargos de Física y Química sin errores de JS.
- Qué falta: las demás áreas (Lengua, Sociales, Filosofía, Ética, Religión, Educación física, Económicas, Tecnología), directivos, orientador y los temas pedagógicos transversales.

## 2026-12-20 (35) · Docentes: 5 lecciones nuevas y 34 preguntas de caso (cartilla.enc)
- Qué: lecciones al final de cada capítulo (para no correr el avance guardado de los clientes), con mapa conceptual, fragmentos textuales de la norma, glosario y letrero «Nuevo»: (1) «Decreto 1814 de 2026: lo que cambió en las reglas del concurso» en Sobre el concurso, sin preguntas; (2) «Guía 49: el manual de convivencia y el acontecimiento pedagógico» en Convivencia, inclusión y evaluar, con 9 preguntas; (3) «Código de Integridad: los cinco valores del servidor público docente» en Competencias, ética y psicotécnica, con 9 preguntas; (4) «Pensamiento computacional» en Tecnología e informática (secundaria) y en Docente de primaria, con 8 preguntas en cada uno; (5) «Trastornos específicos del aprendizaje: Ley 2216 de 2022» en Convivencia, inclusión y evaluar, con 8 preguntas. Tres casos compartidos de 3 preguntas (Los Alisos, La salida pedagógica, Mateo). 9 conceptos nuevos en «Conceptos y normas». CE_NUEVOS actualizado para prueba, nor-conv, cc, esp-tec y esp-dpri.
- Por qué: el análisis de vacíos de la cartilla mostró 0 preguntas sobre Guía 49, Código de Integridad y pensamiento computacional, y solo 6 sobre trastornos del aprendizaje; además el Decreto 1814 del 26-nov-2026 cambió los artículos del Decreto 1075 sobre las pruebas y no estaba en la cartilla. Claudia pidió casos buenos y largos, con mapas conceptuales, conceptos y glosario, y aprobó la maqueta.
- Cómo: casos originales (no se usó material de la competencia), enunciados largos con datos de relleno, 4 opciones y la correcta nunca es la más larga (comprobado con un programa en las 34). Scripts con el texto fuera del repo (contenido pago), en el espacio de trabajo (cart/lecciones.py, preguntas.py, inject_t5.py). Verificado: la base era idéntica a la cartilla publicada; ida y vuelta del cifrado correcta; Chromium 400 px con Tecnología e informática: las 5 lecciones y el caso compartido se ven bien, sin errores de JS.
- Para la otra IA: si agregas lecciones a Docentes, ponlas al final del bloque, como estas.

## 2026-12-16 (34) · Gastrobar POS: se devuelve el diseño anterior en computador (sitio.pak)
- Qué: se retira el diseño de la entrada 33 (menú arriba y cuenta fija a la derecha). gastrobarpossystem/index.html vuelve a ser idéntico a la versión anterior y insertar_correo.py ya no agrega escritorio.part (el archivo queda en herramientas/gastrobar-registro solo como referencia).
- Por qué: Claudia lo vio publicado, no le gustó y pidió devolverlo.

## 2026-12-16 (33) · Gastrobar POS en computador: menú arriba, cuenta fija a la derecha y Tomar pedido con productos a la izquierda (sitio.pak)
- Qué: en pantallas de 1100 px o más, el menú pasa a una barra arriba y Ventas, Contabilidad y Estadísticas se agrupan en «Reportes». Al tocar una mesa, su cuenta se abre fija a la derecha (460 px) sin tapar el plano, la mesa elegida queda marcada con un aro azul y se cambia de mesa con un toque. Abajo del panel queda fija la zona de cobro (total a pagar, cliente, medio de pago y botones). En Tomar pedido los productos van a la izquierda con un globo verde de cantidad, y a la derecha «Por enviar a cocina» (en verde) y «Ya en la cuenta», con el botón Hacer pedido en naranja. No se puede cambiar de mesa ni de sección con un pedido sin enviar; Esc cierra el panel. En tableta y celular todo queda igual. Código nuevo en herramientas/gastrobar-registro/escritorio.part, que insertar_correo.py agrega al final.
- Por qué: Claudia vio el formato de Bold POS y pidió el menú arriba y la zona de facturación fija cada vez que se abre una mesa; aprobó la maqueta y las capturas reales.

## 2026-12-16 (32) · Landing de Gastrobar POS actualizada: cuenta del cliente, pago desde la mesa y capturas nuevas (sitio.pak)
- Qué: la landing (guias/gastrobar-pos-system.html) suma pago desde la mesa en la frase principal, dos tarjetas nuevas (Cuenta del cliente en su celular y Pago desde la mesa), la sección «Tu cliente ve su cuenta y paga desde la mesa» con og-gastrobar-cliente.png (nueva), un punto más en el plan Esencial, pasos 1 y 2 reescritos, una pregunta frecuente nueva y el ingreso de meseros con su correo. Se rehicieron og-gastrobar-salon.png, og-gastrobar-cuenta.png y og-gastrobar-movil.png con la versión actual (pestañas Tomar pedido / Cuenta de la mesa, código del cliente, mesas grandes en celular). Se mantiene el noindex.
- Por qué: Claudia pidió actualizar la landing y notó que la pantalla de la cuenta mostraba una versión vieja del sistema.

## 2026-12-16 (31) · Gastrobar POS oculto al público: fuera del sitemap y con noindex (sitio.pak)
- POR QUÉ: Claudia pidió mantener todo lo del POS oculto al público, accesible solo con el enlace.
- QUÉ: sitemap.xml sin guias/gastrobar-pos-system, guias/gastrobar-terminos ni guias/gastrobar-privacidad (1.047 → 1.044 URL); esas tres páginas llevan <meta name="robots" content="noindex, nofollow"> después del canonical. El POS, el panel y guias/gastrobar-mesa ya tenían noindex. Ninguna otra página del sitio enlaza al Gastrobar.
- CÓMO: copias actualizadas en herramientas/gastrobar-landing/ y herramientas/gastrobar-registro/legal/publicado/. Sitemap validado como XML. Firma HMAC validada.
- PARA LA OTRA IA: no volver a poner páginas del Gastrobar en el sitemap ni enlazarlas desde el sitio.

## 2026-12-16 (30) · Gastrobar POS: «Primeros pasos» y cuenta del cliente desde la mesa con pago Wompi del restaurante (php.pak y sitio.pak)
- POR QUÉ: Claudia pidió (1) un tutorial para el cliente nuevo: datos del negocio, categoría, producto y mesas; (2) que el comensal vea la carta y su cuenta con un código que le da el mesero, pueda llamar al mesero, dejar propina y pagar con Wompi; el dinero va al Wompi de cada restaurante.
- QUÉ:
  1. sitio.pak · gastrobarpossystem/index.html (insertar_correo.py con guia.part): tarjeta «Primeros pasos» solo para administradores (gestionarProductos y gestionarMesas): 4 pasos que se marcan solos (emisor con nombre, NIT, dirección y teléfono; categorías > 0; productos > 0; mesas > 1, porque el negocio nuevo trae Mesa 1), botón Ir con recuadro de ayuda y campo resaltado, se minimiza en «👋 Primeros pasos n/4», «No volver a mostrar» (por dispositivo, clave gbpos-guia-v1).
  2. sitio.pak · gastrobarpossystem/index.html (mesa_pos.part): cada mesa con pedido recibe codigoCliente (6 caracteres sin I, O, 0, 1) que se borra al quedar libre; chip «Código del cliente» con botón Mostrar en la cuenta; cada 12 s mesa_avisos (llamados y pagos) con aviso y sonido; pagos guardados en m.pagosEnLinea y mostrados en la cuenta; tarjeta «Pagos desde la mesa con Wompi» en Medios de pago (llave pública, secreto de integridad y de eventos, activo).
  3. sitio.pak · guias/gastrobar-mesa.html (nueva, noindex): el cliente escribe el código, ve Mi cuenta y Carta, llama al mesero, elige propina (0 o el % del negocio, máx. 10 % de la base sin impuestos, Ley 1935 de 2018) y paga en Web Checkout de Wompi; al volver (?id=) se verifica la transacción.
  4. php.pak · sync.php (parche_sync.py bloque 16, mesa_api.php y mesa_auth.php): acciones públicas mesa_cliente, mesa_llamar y mesa_pagar con límites por IP y por código; índice gastrobar_datos/mesas/codigos.json que se rehace en cada «subir»; el valor a pagar lo calcula el servidor desde la última copia; firma de integridad sha256(ref+centavos+COP+secreto); webhook transaction.updated validado con el secreto de eventos del restaurante; verificación por API pública de Wompi; avisos en mesas/avisos-<id>.json; llaves en mesas/wompi-<id>.json (fuera de los datos sincronizados); acciones con sesión mesa_wompi y mesa_avisos.
- CÓMO: probado con PHP local y Chromium (POS 1280 px y 390 px, cliente 390 px): código asignado e indexado, código falso rechazado, cuenta y carta, llamado recibido en el POS, llaves de prueba guardadas, firma de integridad correcta, webhook con firma falsa rechazado y con firma buena aprobado, cliente «pagado» y POS con el pago; sin errores de JS. Firmas HMAC validadas.
- FALTA: probar con llaves reales de Wompi (sandbox o producción) de un restaurante; el cierre de la cuenta tras el pago sigue siendo manual (medio de pago Wompi).

## 2026-12-16 (29) · Gastrobar POS: sin descargas automáticas de copias .json en los dispositivos (sitio.pak)
- POR QUÉ: Claudia vio que al abrir el registro se descargaba un .json. Era la copia automática «negocio-borrado»: había eliminado negocios en el panel y el navegador, al enterarse, descargaba los datos antes de reiniciarse. A un cliente le pasaría lo mismo y lo confundiría.
- QUÉ: gastrobarpossystem/index.html (insertar_correo.py): reiniciarPorBorrado ya no llama descargarCopia (la copia queda en gastrobar_datos/papelera del servidor). «Crear otro negocio en este navegador» solo descarga la copia si hay datos que el servidor aún no tiene (sucioSync); si está todo en el servidor, solo confirma y limpia. Las copias que pide el administrador (Descargar copia, antes de Borrar todo, antes de restaurar, botones de conflicto de sincronización) siguen igual.
- CÓMO: probado con PHP local y Chromium 390 px: registro, negocio eliminado en el servidor, reapertura del registro → cero descargas, navegador sin usuarios ni sincronización; sin errores de JS. Firma HMAC validada; solo cambia gastrobarpossystem/index.html.

## 2026-12-15 (28) · Noticia: salario mínimo 2027 y derechos de participación (sitio.pak)
- POR QUÉ: Claudia pidió una noticia sobre el salario mínimo. El 15-dic Gobierno, empresarios y sindicatos acordaron el 10,1 % para 2027, y eso cambia lo que cuesta inscribirse a un concurso de la CNSC (Ley 1033/2006 art. 9: 1 SMLDV técnico y asistencial, 1,5 SMLDV demás niveles; Decreto 3373/2007 redondea a la cincuentena siguiente).
- QUÉ: guias/noticia-salario-minimo-2027-derechos-participacion-concursos.html (nueva, chip GEN «Todos los concursos»), og-noticia-salario-minimo-2027-derechos-participacion-concursos.png (nueva), tarjeta y enlace en guias/noticias-concursos.html (la principal sigue siendo Procuraduría 17 de abril) y sitemap.xml. Valores: mínimo $1.750.905 → $1.927.746; auxilio $249.095 → $294.254; total $2.000.000 → $2.222.000. Derechos: técnico/asistencial $58.400 (Res. CNSC 562 de 2026) → cerca de $64.300; demás niveles cerca de $87.550 → cerca de $96.400 (cálculo propio, aclarado como tal; la CNSC fija el valor en enero).
- CÓMO: herramientas/noticias/mknot_smlv_2027.py (plantilla: noticia Procuraduría 17 de abril) y og-salario-minimo-2027.html. Fuentes: Infobae y Publimetro (15-dic), Infobae (derechos 2026), Decreto 3373/2007 en Función Pública. Vista previa a 390 px sin errores. Firma HMAC validada.

## 2026-12-14 (27) · Gastrobar POS: plano de mesas con más espacio en el celular (sitio.pak)
- POR QUÉ: Ariel pidió más espacio para las mesas en el celular: el encabezado, el resumen, la leyenda y el letrero de la prueba gratis ocupaban media pantalla, y «Dictar pedido» tapaba la última fila.
- QUÉ: gastrobarpossystem/index.html (insertar_correo.py), solo para pantallas de hasta 640 px: letrero de prueba gratis en una franja delgada (texto, «Activar mi plan» y × en una fila); sin la frase «Toca una mesa…»; título, resumen y leyenda más pequeños (leyenda en una línea, desliza si no cabe); mesas 3 por fila con más separación, círculo de 80 a 97 px (+10 % y otro +10 %, pedido por Ariel) y textos en la misma proporción; espacio abajo para que «Dictar pedido» no tape mesas. En computador no cambia nada.
- CÓMO: maqueta en Chromium 390 px con 9 mesas aprobada por Ariel; sin errores de JS. Firma HMAC validada; solo cambia gastrobarpossystem/index.html.

## 2026-12-14 (26) · Gastrobar POS: los negocios solo nacen con la prueba de 5 días o la compra, y /gastrobarpossystem abre la landing (php.pak y sitio.pak)
- POR QUÉ: Ariel eliminó los negocios de prueba en el panel y, en el celular, el sistema le pidió «Crea el administrador principal» (creaba un negocio suelto). Pidió que un negocio solo se cree con la prueba de 5 días o al comprar, y que www.concursosdelestado.com/gastrobarpossystem lleve primero a la landing; desde ella «Ingresar» o «Crear negocio» entran al sistema.
- QUÉ:
  1. php.pak · sync.php (parche_sync.py bloque 15): «crear» sin datos de registro responde registro_requerido (403).
  2. sitio.pak · gastrobarpossystem/index.html (insertar_correo.py): un dispositivo nuevo siempre muestra «Ingresar» (correo y contraseña) con el enlace «Crea tu negocio con 5 días gratis»; ya no se muestra «Crea el administrador principal» ni se crea el negocio automáticamente (crearNegocioAuto ya no se llama). Si el dispositivo no tiene negocio (sin usuarios ni sincronización) y la dirección no trae ?entrar=, ?registro=, ?plan= ni #registro, redirige a /guias/gastrobar-pos-system. Un dispositivo con negocio entra directo.
  3. sitio.pak · guias/gastrobar-pos-system.html (herramientas/gastrobar-landing/): los dos botones «Ingresar» apuntan a /gastrobarpossystem/?entrar=1.
- CÓMO: probado con PHP local y Chromium 390 px: sin negocio → landing; ?entrar=1 → Ingresar; registro de «Bar Uno»; después la misma dirección entra directo; un celular nuevo entra con el correo y trae el negocio; sin errores de JS. Firmas HMAC validadas; cambian sync.php, index.html y la landing.
- NOTA: al eliminar un negocio en el panel, sus dispositivos se reinician (queda copia en gastrobar_datos/papelera).

## 2026-12-14 (25) · Gastrobar POS: entrar con un correo que está en dos negocios y sincronizar sin bloqueo por correos que el negocio ya tenía (php.pak y sitio.pak)
- POR QUÉ: tras la entrada (24), Ariel no pudo entrar con el mesero y, al entrar con su correo, abría otro negocio. Su correo estaba en dos negocios: correos.json lo apuntaba al primero, y «subir» rechazaba (correo_usado) toda la sincronización de su negocio, así que el mesero nunca llegó al servidor.
- QUÉ:
  1. php.pak · sync.php (parche_sync.py bloque 14): «entrar» con correo busca en todos los negocios un usuario activo con ese correo y esa contraseña (negocio_por_usuario ahora compara también el correo; tope 40 intentos por IP cada 15 min); si coinciden varios responde negocio_requerido con opciones (negocio y nombre). correos_ajenos ignora los correos que el negocio ya tenía guardados: solo se rechaza un correo nuevo que pertenece a otro negocio. Comparación del correo sin mayúsculas.
  2. sitio.pak · gastrobarpossystem/index.html (insertar_correo.py): si el servidor responde negocio_requerido con opciones, se muestra una ventana «¿A qué negocio quieres entrar?» y se vuelve a entrar con el negocio elegido.
- CÓMO: probado con PHP local y Chromium: dos negocios con el mismo correo y contraseña; el mesero nuevo se sube al servidor; entra desde el celular (390 px); con el correo repetido aparece la ventana y entra al negocio elegido; sin errores de JS. Firmas HMAC validadas; solo cambian sync.php e index.html.
- FALTA: dejar un solo negocio con ese correo (borrar los de prueba en el panel).

## 2026-12-13 (24) · Gastrobar POS: correo obligatorio y único para todos los usuarios; se entra con correo (php.pak y sitio.pak)
- POR QUÉ: Ariel pidió exigir correo y contraseña a todos los usuarios para evitar usuarios duplicados; con usuarios sin correo, el ingreso tenía que adivinar el negocio.
- QUÉ:
  1. php.pak · gastrobarpossystem/api/sync.php: acción correo_libre (con sesión; dice si el correo está libre o ya es de este negocio, según gastrobar_datos/correos.json). En «subir», si algún usuario trae un correo que pertenece a otro negocio, responde correo_usado (409) y no guarda.
  2. sitio.pak · gastrobarpossystem/index.html: en Usuarios el correo es obligatorio al crear y al editar («Correo (obligatorio: con él entra al sistema)»), se valida el formato y se consulta correo_libre antes de guardar; aviso con los usuarios activos que aún no tienen correo; la pantalla de ingreso pide «Correo».
- CÓMO: herramientas/gastrobar-registro/ (parche_sync.py bloque 13, sync.php, insertar_correo.py, que se aplica después de insertar_cabecera.py sobre el index); herramientas/gastrobar-panel/index-final.html actualizado. Probado con PHP local y Chromium: sin correo → rechazado; correo de otro negocio → rechazado; correo nuevo → creado; el mesero entra desde el celular (390 px) con correo y contraseña temporal y se le pide cambiarla; sin errores de JS. Firmas HMAC validadas; solo cambian sync.php e index.html.
- FALTA: los usuarios antiguos sin correo (p. ej. el admin de Ariel) deben agregarlo desde Usuarios.

## 2026-12-13 (23) · Gastrobar POS: entrar solo con usuario (sin correo) cuando hay varios negocios (php.pak)
- POR QUÉ: Ariel creó un mesero sin correo y no pudo entrar desde un celular: con más de un negocio en el servidor, «entrar» sin correo ni nombre de negocio no sabía a qué negocio pertenecía el usuario.
- QUÉ: sync.php, función negocio_por_usuario: si hay varios negocios y el usuario no tiene correo, busca los negocios donde ese usuario está activo y verifica la contraseña (máximo 12 verificaciones por intento); entra al único que coincide; si coinciden dos, responde negocio_requerido. Límite de 20 intentos por IP cada 15 minutos (gastrobar_datos/entrar_ip.json).
- CÓMO: probado con PHP local: dos negocios con «mesero1» y contraseñas distintas entran cada uno a su negocio; contraseña errada → ingreso. Firma HMAC validada; solo cambia sync.php.

## 2026-12-13 (22) · Gastrobar POS: todo en el panel, clave desde el panel, y registro que suelta solo el negocio guardado en el navegador (php.pak y sitio.pak)
- POR QUÉ: Ariel señaló que lo de /admin/?gastrobar=1 debía estar en el panel; y pidió que el registro funcione aunque el navegador ya tenga un negocio (todo queda en el hosting).
- QUÉ:
  1. php.pak · admin/index.php: /admin/?gastrobar=1 queda solo para crear o recuperar la clave del panel (se quitaron la lista de negocios y las acciones, que ya están en el panel).
  2. php.pak · sync.php: acción panel_clave (cambiar la clave del panel con la actual; cierra las demás sesiones).
  3. sitio.pak · guias/gastrobar-panel.html: botón «Cambiar clave».
  4. sitio.pak · gastrobarpossystem/index.html: al abrir el registro en un navegador con negocio, primero sincroniza; si todo está en el hosting y el usuario principal tiene correo, suelta solo el negocio del navegador y recarga el registro limpio (sin copias ni preguntas; conserva ?plan=). Si faltan cambios por subir, avisa y ofrece copia; si el principal no tiene correo, no lo suelta y pide agregarlo o usar incógnito.
- CÓMO: probado con PHP local y Chromium: soltar automático tras registrar «Bar Uno», bloqueo sin correo, clave creada en /admin, cambio con clave actual errada y correcta, ingreso con la nueva. Firmas HMAC validadas.

## 2026-12-13 (21) · Panel de Gastrobar movido a /guias/gastrobar-panel (sitio.pak y php.pak)
- POR QUÉ: /gastrobarpossystem/panel daba 404: el actualizador del servidor solo instala sus rutas permitidas y saltó gastrobarpossystem/panel.html.
- QUÉ: el panel pasa a guias/gastrobar-panel.html (ruta permitida; noindex, no está en el sitemap) con la API y las fuentes en rutas absolutas; se quita gastrobarpossystem/panel.html del paquete; admin/index.php enlaza a /guias/gastrobar-panel. Misma clave y mismas funciones.
- CÓMO: probado con PHP local y Chromium (ingreso, resumen, enlace desde /admin). Firmas HMAC validadas.
- NOTA PARA LA OTRA IA: archivos nuevos solo en rutas que el actualizador instala (guias/*.html, concursos/*.html, og-*.png, y los archivos ya existentes); gastrobarpossystem/ solo acepta los archivos que ya estaban.

## 2026-12-13 (20) · Gastrobar POS: registro con documento y correo verificado por código, crear otro negocio en el mismo navegador y panel sin ventas (php.pak y sitio.pak)
- POR QUÉ: Ariel pidió que el registro pida nombre del negocio, NIT o cédula, correo, WhatsApp, y que verifique el correo con un código; no podía crear un negocio porque su navegador ya tenía uno; y el panel no debe mostrar las ventas de los clientes.
- QUÉ:
  1. php.pak · sync.php: acciones reg_codigo (código de 6 dígitos al correo, vence en 15 min, reenvío cada 60 s, máximo 6 envíos por IP por hora, rechaza correos ya registrados) y reg_validar (5 intentos; entrega una ficha de un solo uso de 30 min). «crear» con registro exige la ficha del mismo correo y tipo/número de documento (NIT, CC, CE); guarda correo_verificado, tipo_documento y documento en la cuenta y en la aceptación. Panel: sin ventas (se quitaron de la lista, la ficha y la API) y con documento y fecha de verificación.
  2. php.pak · _correo.php: ce_enviar acepta la cabecera interna X-Nombre-Remitente para usar otro nombre (el registro envía como «Gastrobar POS System» desde el mismo buzón envios@). Nada más cambia para Concursos del Estado.
  3. sitio.pak · gastrobarpossystem/index.html: «Crea tu negocio» en 3 pasos (Datos → Correo → Usuario). Si el navegador ya tiene un negocio: botón «Crear otro negocio en este navegador» que descarga una copia, avisa si los datos no están confirmados en el servidor, limpia el navegador y recarga el registro.
  4. sitio.pak · panel.html sin ventas; términos v2026-12-14 y política v2026-12-14.2 (documento, WhatsApp y verificación del correo).
- CÓMO: herramientas/gastrobar-registro/ (verificacion_api.php y parche_sync.py, parche_correo.py, registro.js, insertar_registro.py, legal/), herramientas/gastrobar-panel/. Probado con PHP local (correo a archivo) y Chromium 390 px: código errado y correcto, registro de «Bar Uno», crear «Bar Dos» en el mismo navegador con copia descargada, correo ya usado, crear sin verificar → sin_verificar, panel sin ventas. Firmas HMAC validadas.
- FALTA: probar un envío real de código (depende del SMTP del sitio). NIT, dirección y correo de AVILA SYSTEM S.A.S. en los documentos.

## 2026-12-13 (19) · Gastrobar POS: panel de administración aparte, celular en el registro y pestañas de la mesa en la barra (php.pak y sitio.pak)
- POR QUÉ: Ariel pidió el panel de administración completo de Gastrobar POS System (resumen con cifras, ficha de cada negocio, pagos e ingresos, seguimiento comercial), aparte y con su propia clave; pidió además poner las pestañas «Tomar pedido / Cuenta de la mesa» al lado del nombre de la mesa. También se corrige un error propio: una prueba del 13-dic creó en el servidor real el negocio vacío «prueba-x» (antes de instalarse la versión nueva); se agregan botones para eliminarlo.
- QUÉ:
  1. php.pak · gastrobarpossystem/api/sync.php: acciones panel_* (panel_entrar con clave bcrypt de gastrobar_datos/panel.json, sesiones de 12 h, bloqueo tras 8 intentos en 15 min; panel_resumen, panel_negocios, panel_negocio, panel_pagos, panel_seguimiento, panel_copia, panel_accion: pagar con monto/días/medio/nota, +5 días de prueba, plan, suspender, cerrar sesiones, nota interna, contraseña temporal, desbloquear, eliminar a papelera). Registro: celular obligatorio (10 dígitos, empieza por 3) guardado en la cuenta y en la aceptación.
  2. php.pak · admin/index.php: en /admin/?gastrobar=1 recuadro para crear o cambiar la clave del panel y botón «Eliminar negocio» (pide escribir el identificador; mueve a gastrobar_datos/papelera).
  3. sitio.pak · gastrobarpossystem/panel.html (nuevo): /gastrobarpossystem/panel con Resumen, Negocios (filtros, CSV, ficha), Pagos e ingresos (por mes, CSV) y Seguimiento comercial (mensajes de WhatsApp listos).
  4. sitio.pak · gastrobarpossystem/index.html: campo Celular (WhatsApp) en «Crea tu negocio» (política v2026-12-14) y pestañas de la mesa dentro de la barra oscura en computador.
  5. sitio.pak · guias/gastrobar-privacidad.html versión 2026-12-14 (celular entre los datos del registro y avisos por WhatsApp).
- CÓMO: herramientas/gastrobar-panel/ (panel.html, panel_api.php, index-final.html), herramientas/gastrobar-registro/ (parche_sync.py incluye panel_api.php), herramientas/gastrobar-vistas-mesa/insertar_cabecera.py. Cadena del index: gastrobar-busca-compras → insertar_registro.py → insertar_cabecera.py. Probado con PHP local y Chromium (1440, 1100 y 390 px): clave desde /admin, ingreso con clave errada y correcta, cifras, filtros, pago → Activo, nota, contraseña temporal, seguimiento con enlace wa.me, eliminación, registro con celular; sin errores de JS. Firmas HMAC validadas.
- FALTA: eliminar «prueba-x» desde el panel o desde /admin/?gastrobar=1. NIT, dirección y correo de AVILA SYSTEM S.A.S. en términos y política.

## 2026-12-13 (18) · Gastrobar POS: registro de negocios con prueba de 5 días, términos y política, y superadministrador (php.pak y sitio.pak)
- POR QUÉ: Ariel pidió que cada negocio cree solo su usuario y contraseña para la prueba, con aceptación obligatoria de términos y política guardada como respaldo, y un superadministrador para rescatar a los clientes que se equivoquen.
- QUÉ:
  1. php.pak · gastrobarpossystem/api/sync.php: «crear» con `registro` (aceptación obligatoria de términos y política, plan esencial/pro, nombre, correo); guarda `cuenta` (plan, prueba_hasta = +5 días, pagado_hasta) y `aceptacion` (fecha, versiones, IP, navegador) en el negocio y una línea en gastrobar_datos/aceptaciones.log. Sin registro solo se crea el primer negocio del servidor (los demás: error registro_requerido). Al vencer: entrar, bajar, subir y estado responden 402 «vencido» (los datos se conservan). Acción «cuenta». Plan Esencial: máximo 5 usuarios activos (subir responde limite_usuarios) y 3 dispositivos (tokens: el más antiguo sale). MAX_NEGOCIOS 300. Los negocios anteriores (sin `cuenta`) siguen sin plan ni vencimiento.
  2. php.pak · admin/index.php: /admin/?gastrobar=1 (solo con sesión de administradora): lista de negocios con plan, estado, vencimiento y aceptación; registrar pago (días), +5 días de prueba, cambiar plan, suspender, descargar copia, cerrar sesiones; por usuario: contraseña temporal (PBKDF2 igual al POS, con cambio obligatorio) y desbloquear. Bitácora de acciones en el negocio. Los negocios anteriores al registro solo muestran copia, sesiones y rescate de usuarios.
  3. sitio.pak · gastrobarpossystem/index.html: pantalla «Crea tu negocio» (#registro, ?plan=), enlace desde el ingreso y desde «Crear un negocio nuevo»; al registrarse entra solo; aviso de días de prueba; bloqueo al vencer (WhatsApp, revisar de nuevo, descargar copia, cerrar sesión); límite de usuarios del plan Esencial en el POS; tras una contraseña temporal no entra solo en un dispositivo nuevo y pide cambiarla.
  4. sitio.pak · guias/gastrobar-terminos.html y guias/gastrobar-privacidad.html (versión 2026-12-13, AVILA SYSTEM S.A.S.) y la página de venta con los botones hacia el registro y enlaces a ambos documentos; sitemap con las dos páginas.
- CÓMO: herramientas/gastrobar-registro/ (parche_sync.py, gb_admin.php + parche_admin.py, registro.js + insertar_registro.py, legal/). Probado con servidor PHP local y Chromium: registro (rechaza sin aceptar), entrada automática, segundo dispositivo por correo, vencimiento → bloqueo, pago desde el superadministrador → acceso de nuevo, contraseña temporal → cambio obligatorio, límite de 5 usuarios en el servidor. php -l sin errores. Firmas HMAC de php.pak y sitio.pak validadas (anterior y nueva).
- FALTA: NIT, dirección del domicilio y correo de AVILA SYSTEM S.A.S. en términos y política (hoy solo nombre y WhatsApp 316 698 2472). IVA: se asumió precio total (computación en la nube excluida, ET art. 476 num. 21), por confirmar con el contador. Ariel debe poner correo a su usuario administrador del Gastrobar anterior (con varios negocios, el ingreso en un equipo nuevo es por correo). Cobro automático con Wompi: pendiente (hoy los pagos se registran en el superadministrador).

## 2026-12-13 (17) · Gastrobar POS: buscador de productos en Compras (sitio.pak)
- POR QUÉ: Ariel pidió una barra de búsqueda en «Agregar producto a la compra», porque la lista de productos es larga.
- QUÉ (solo gastrobarpossystem/index.html): campo «Buscar producto» sobre la lista «Producto»; filtra mientras se escribe (sin tildes ni mayúsculas, varias palabras parciales), elige la primera coincidencia y llena el costo sugerido; muestra cuántos coinciden o «Ningún producto coincide»; Enter pasa a la cantidad; se limpia al agregar la línea y al usar «Comprar» desde Inventario.
- CÓMO: herramientas/gastrobar-busca-compras/insertar_busca.py sobre el index publicado (entrada 16); envuelve pintarCompras para conservar la lista completa. Probado en Chromium 1366 y 390 px: «negra» → 2 productos, «cordilleras negr» → 1, costo sugerido y línea agregada, sin errores. Firma HMAC validada; 1 archivo cambia.

## 2026-12-13 (16) · Gastrobar POS: en computador, «Tomar pedido» y «Cuenta de la mesa» en pestañas separadas (sitio.pak)
- POR QUÉ: Ariel pidió dividir la ventana de la mesa entre tomar pedido y la cuenta, de forma intuitiva (antes, en computador, menú, pedido y cuenta salían juntos en tres columnas).
- QUÉ (solo gastrobarpossystem/index.html, pantallas de 1001 px o más):
  1. Dos pestañas grandes bajo el encabezado de la mesa: «Tomar pedido» (carta + pedido nuevo, con aviso naranja «N sin confirmar») y «Cuenta de la mesa» (consumo, descuentos, propina y cobro, centrada; muestra el total a pagar y cuántas líneas tiene).
  2. Al abrir: mesa libre → Tomar pedido; mesa con consumo o de crédito → Cuenta. Quien solo pide ve Tomar pedido; quien solo cobra ve la Cuenta.
  3. Al confirmar un pedido pasa sola a la Cuenta; en la Cuenta, botón «+ Agregar productos» vuelve a la carta.
  4. Celular sin cambios (sigue Menú / Pedido / Cuenta).
- CÓMO: herramientas/gastrobar-vistas-mesa/insertar_vistas.py sobre el index publicado (entrada 12); envuelve abrirMesa como ya hacía el código móvil; la lógica de pedidos y cobro no cambia. Probado en Chromium 1440 y 390 px: flujo libre → pedido → confirmar → cuenta → agregar → reabrir ocupada → cuenta, sin errores. Firma HMAC validada; 1 de 1.475 archivos cambia.

## 2026-12-13 (15) · Página de venta del Gastrobar movida a /guias/gastrobar-pos-system (sitio.pak)
- POR QUÉ: la entrada (14) no quedó en vivo: el actualizador del servidor solo instala rutas de su lista fija y saltó gastrobar.html y gbpos/*.webp (en vivo daban 404), mientras sitemap.xml sí se actualizó y apuntaba a una página inexistente.
- QUÉ: la página pasa a guias/gastrobar-pos-system.html (ruta permitida) y las imágenes a og-gastrobar-logo/salon/cuenta/movil.png en la raíz (patrón og-*.png permitido; PNG de 256 colores, 33 a 102 KB). Se quitan del paquete gastrobar.html y gbpos/. sitemap.xml apunta a /guias/gastrobar-pos-system. Mismo contenido de la entrada (14).
- CÓMO: firma HMAC validada (anterior y nueva); solo cambia sitemap.xml, 5 archivos salen y 5 entran.
- FALTA: si se quiere la dirección corta /gastrobar, Ariel debe agregar gastrobar.html (y la carpeta de imágenes que se use) a la lista $ok de actualizar.php en el servidor, o una regla de redirección en el .htaccess raíz: RewriteRule ^gastrobar/?$ /guias/gastrobar-pos-system [R=301,L].

## 2026-12-13 (14) · Página de venta de Gastrobar POS System en /gastrobar (sitio.pak)
- POR QUÉ: Ariel pidió la zona comercial para vender el POS a negocios externos: mensualidad por planes, 5 días de prueba, en concursosdelestado.com/gastrobar, con la facturación electrónica como «próximamente», precios 30 % por debajo del mercado.
- QUÉ: archivos nuevos gastrobar.html y gbpos/ (logo.png, salon.webp, cuenta.webp, movil.webp; capturas del sistema con datos de ejemplo inventados) y /gastrobar en sitemap.xml. Contenido: portada con el sistema en 3D, 13 funciones que existen hoy (incluye pedido por voz), sección «En camino» (facturación electrónica DIAN, domicilios, dividir la cuenta), planes Esencial $59.900/mes (hasta 5 usuarios y 3 dispositivos) y Pro $109.900/mes (sin límite, cabina de música, soporte prioritario), 3 pasos, preguntas frecuentes. La prueba gratis se pide por WhatsApp 316 698 2472 (botones con mensaje prellenado por plan). Sin enlaces a páginas que aún no existen.
- PRECIO: mercado de POS con mesas y comandas (dic-2026): entrada Fudo $62.900, Gestro $79.000, Vendty $85.000, Loggro Restobar $120.990, Siigo $124.992 (mediana $85.000 → −30 % ≈ $59.900); planes completos Alegra Pro $139.900 y Loggro Estándar $175.990 (≈ $158.000 → −30 % ≈ $109.900). Todos ellos incluyen facturación DIAN; nosotros aún no.
- CÓMO: fuente en herramientas/gastrobar-landing/. Probado en Chromium a 1440 y 390 px sin errores ni desbordes. Firma HMAC validada (anterior y nueva); solo cambia sitemap.xml y se agregan 5 archivos.
- FALTA: zona de registro con aceptación obligatoria de términos y política (guardada como respaldo), prueba de 5 días y límites por plan aplicados en el servidor (sync.php), cobro mensual con Wompi, términos de uso y política de datos del POS (falta razón social/NIT del vendedor e IVA). Mientras tanto la prueba se activa a mano por WhatsApp.

## 2026-12-13 (13) · Servidor: micrófono permitido solo en el Gastrobar (.htaccess, fuera del repositorio)
- POR QUÉ: el dictado por voz no funcionaba; el .htaccess raíz manda Permissions-Policy con microphone=(), que bloquea el micrófono en todo el sitio.
- QUÉ: Ariel agregó por cPanel en public_html/gastrobarpossystem/.htaccess la línea `Header always set Permissions-Policy "camera=(), microphone=(self), geolocation=()"` (con always, para pesar igual que la raíz). La raíz sigue con microphone=(). Verificado en vivo: /gastrobarpossystem/ responde microphone=(self) y la página principal microphone=(). Ariel probó el dictado en el celular: funciona.
- PARA LA OTRA IA: los .htaccess no viajan en sitio.pak; no quitar esa línea. Si se cambia la política de la raíz, mantener el micrófono bloqueado fuera del Gastrobar.

## 2026-12-13 (12) · Gastrobar POS: pedido por voz para meseros (sitio.pak)
- POR QUÉ: Ariel pidió que el mesero pueda dictar desde el celular («mesa 5, 2 águilas, una póker, una costeña, una hamburguesa Monroe») y que el sistema lo anote en esa mesa, siempre con confirmación y con posibilidad de cambiarlo antes.
- QUÉ (solo gastrobarpossystem/index.html):
  1. Botón «Dictar pedido» en el plano del salón (en celular, botón flotante) y otro dentro de cada mesa, junto a «Hacer pedido». Solo con permiso tomarPedidos.
  2. Reconocimiento de voz del navegador (SpeechRecognition, es-CO; Chrome Android y Safari iPhone, requiere internet y permiso de micrófono). Si no hay micrófono, se puede escribir el pedido.
  3. Interpretación local, sin costo: mesa («mesa 5», «mesa cinco», «barra 2»), cantidades en número o palabra (un, una, unas, dos…), separadores (coma, «y»), productos de la carta por coincidencia aproximada (tildes, plurales, errores de una letra) y notas («sin cebolla», «con poco hielo») que van a la nota para cocina.
  4. Ventana «Revisa y corrige el pedido»: cambiar mesa, producto, cantidad, quitar o agregar a mano y editar la nota; marca en amarillo lo dudoso o lo que supera el inventario; no deja seguir con productos sin elegir.
  5. «Revisar y confirmar» abre la mesa con los productos en el carrito y la confirmación de siempre; solo al confirmar se anota, va a comandas y sale del inventario (mismo código de antes).
- CÓMO: herramientas/gastrobar-voz/insertar.py aplica reemplazos exactos sobre el index.html publicado (entrada 11) e inserta voz.js al final del último script. Firma HMAC validada (anterior y nueva); 1 de 1.470 archivos cambia. Probado en Chromium con dictado simulado, 390 px y escritorio: «mesa 5, dos águilas…» quedó en Mesa 5 con la cantidad editada y la nota en comandas; «unas alitas con salsa aparte», mesa inexistente y producto ambiguo (Águila / Águila Light) se marcan para revisar. Sin errores de JS.
- FALTA: probar el micrófono real en celulares (Android y iPhone) en el local. Opcional después: palabras alternativas por producto (p. ej. «monroe» → Hamburguesa Monroe) configurables en Productos. Mencionar en la política de datos que el dictado usa el reconocimiento de voz de Google o Apple.

## 2026-12-13 (11) · Gastrobar POS: sin «Joplin Gastrobar» como nombre comercial por defecto (sitio.pak)
- POR QUÉ: para vender el sistema a negocios externos; cada negocio nuevo debe poner su propio nombre. El nombre del producto se queda como GASTROBAR POS SYSTEM (Ariel descartó «JANIS GastroBarPos»).
- QUÉ: en gastrobarpossystem/index.html, la configuración por defecto del emisor pasa de nombreComercial: "Joplin Gastrobar" a nombreComercial: "". Único cambio. Los negocios ya creados conservan el nombre que tienen guardado. Copia en herramientas/gastrobar-sin-joplin/index.html.
- CÓMO: reemplazo exacto sobre el index.html publicado (el de la entrada 10); solo cambia ese archivo de los 1.470 del paquete; firma HMAC validada contra la anterior y la nueva. Probado en Chromium (escritorio y 390 px): crear administrador, ingresar, sin errores de JS.
- FALTA: diagnóstico para vender a externos (permisos verificados en el servidor, facturación electrónica real con proveedor tecnológico, planes y cobro, dominio, términos de uso). Borrar api/sync.php.prev por cPanel.

## 2026-12-13 (10) · Gastrobar POS: módulo Estadísticas publicado en sitio.pak (firmado)
- POR QUÉ: cierra el pendiente de la entrada (9). En el Gastrobar, Estadísticas > Ventas y > Pedidos decía «Módulo en construcción»; Ariel pidió publicarlo por git y no por cPanel.
- QUÉ: dentro de sitio.pak solo se reemplazó gastrobarpossystem/index.html (660.266 → 673.380 bytes) por herramientas/gastrobar-estadisticas/index.html. Los otros 1.469 archivos del paquete quedan idénticos byte a byte (comparado archivo por archivo; 1.470 antes y después).
- CÓMO: se confirmó que el index.html publicado es igual a index.anterior.html; zip reconstruido con los mismos nombres, fechas y compresión; firma CS1 + HMAC-SHA256 con la clave 'site'. Antes de firmar se validó la clave contra la firma del sitio.pak anterior (válida) y luego la firma nueva (válida).
- FALTA: verificar en vivo cuando el cron lo instale. Borrar por cPanel gastrobarpossystem/api/sync.php.prev (copia vieja, accesible desde la web, no está en php.pak).

## 2026-12-13 (9) · Gastrobar POS: módulo Estadísticas (Ventas y Pedidos) listo, FALTA firmar y publicar el paquete
- POR QUÉ: en gastrobarpossystem/index.html el menú Estadísticas > Ventas y > Pedidos decía «Módulo en construcción». Ariel pidió terminarlo y publicarlo por git, sin subir archivos a mano por cPanel.
- QUÉ: herramientas/gastrobar-estadisticas/index.html es el index.html del Gastrobar con el módulo nuevo (vista-estadisticas, pestañas Ventas y Pedidos, períodos hoy/ayer/7/30/mes, descarga CSV). Permiso: reutiliza verDashboard. Solo cambia ese archivo; index.anterior.html es el que estaba publicado (660.266 bytes, el de sitio.pak) y parche-estadisticas.py es el parche exacto aplicado sobre él.
- CÓMO: parche con reemplazos exactos sobre la versión publicada; probado en Chromium (crear administrador, ingresar, ventas y cancelados de ejemplo): sin errores de JS, pestañas y filtros funcionan, escritorio y 390 px.
- FALTA (para la IA que tiene la clave HMAC): reemplazar gastrobarpossystem/index.html dentro de sitio.pak por herramientas/gastrobar-estadisticas/index.html, volver a firmar con HMAC y publicar. La IA que escribió esto NO tiene la clave, por eso no tocó sitio.pak. Además, api/sync.php.prev (copia vieja del código) estaba suelta en el servidor: borrarla por cPanel; no está en php.pak.

## 2026-12-13 (8) · wompi.php (solo servidor): DIAN ya no acepta pedidos nuevos por ninguna vía
- POR QUÉ: pendiente del 12-dic (DIAN terminó). La página de pago ya no ofrecía DIAN, pero acceso/wompi.php seguía creando el pedido si alguien armaba el pago a mano con concurso=dian, y chat.php y whatsapp.php también llaman a wp_crear.
- QUÉ: al inicio de wp_crear(), si el concurso es 'dian' devuelve error 'cerrado' (HTTP 410) con el mensaje «El concurso DIAN terminó y ya no vendemos su cartilla interactiva. Tenemos Procuraduría, Docentes, CAR y ESE 2…». No se crea ningún pedido. Los pedidos DIAN ya creados que Wompi apruebe se siguen procesando en wp_procesar (nadie que pagó se queda sin código). Precios, otros concursos, webhook y consulta a Wompi sin cambios.
- CÓMO: parche sobre la versión del 7-dic (con wp_consultar); php -l sin errores. Ariel lo subió por cPanel el 13-dic. Verificado en vivo: ?activo=1 → activo:true; POST crear con concurso=dian → 410 'cerrado'.
- PARA LA OTRA IA: wompi.php no está en php.pak; vive solo en el servidor. No reintroducir 'dian' en flujos de pago.

## 2026-12-13 (7) · Las 4 páginas de descarga de ebooks por nivel recuperan el precio de la cartilla (sitio.pak)
- POR QUÉ: Ariel aclaró que en el sitio los precios se quedan; solo los ebooks en PDF van sin precio. (La franja de pago se iba a dejar sin precio y se deshizo antes de publicar.)
- QUÉ: en guias/ebook-docentes-preescolar-primaria, ebook-docentes-secundaria-media, ebook-docente-orientador y ebook-directivos-docentes, «Consulta el valor vigente en la página de precios o escríbenos por WhatsApp.» vuelve a «Pago único desde $50.000 según el nivel de tu cargo.», igual que las demás páginas de ebook.
- REGLA: precios en el sitio sí; en los PDF de ebooks no.

## 2026-12-13 (6) · Docentes: 4 ebooks gratis por nivel con página de descarga y las 4 guías por nivel ampliadas para Google (sitio.pak, php.pak)
- POR QUÉ: Ariel pidió ebooks gratis por nivel (sin precios) y páginas con la misma información para aparecer mejor en buscadores. Se ampliaron las guías que ya estaban indexadas en vez de crear páginas que compitan.
- QUÉ:
  1. php.pak: ebooks 'dpp' (preescolar y primaria, Drive 1dyKj3LkD17VoVV5h9dsBjZ9STaomKzJd), 'dsm' (secundaria y media, 1vHziU3dqep3jWs2Dr73w9GWJnS9HmEqk), 'dor' (orientador, 18ghE0rgO4O-rBTyP_kbVN06J8XrmVrBm), 'ddi' (directivos, 13sobhI3hxOL7RHkteic1OJgSnUHym17c) en descargar.php ($EB), _suscripcion.php (ce_ebooks y mensaje de envío), confirmar.php y acceso/lib.php (cm_dl_url). Entrega por el enlace público de Drive.
  2. sitio.pak: 4 páginas nuevas guias/ebook-docentes-preescolar-primaria, ebook-docentes-secundaria-media, ebook-docente-orientador, ebook-directivos-docentes (clon del formulario de ebook-soportes-docente con su clave, portada, 3 páginas de vista previa, imagen 1200x630 y JSON-LD Article + DigitalDocument). En el recuadro de la cartilla se quitó el precio («Consulta el valor vigente en la página de precios…»).
  3. sitio.pak: doc-guia-preescolar-primaria, doc-guia-areas, doc-guia-orientador y doc-guia-directivos con título y descripción nuevos, «revisado el 13 de diciembre de 2026», tarjeta del ebook, secciones nuevas (vacantes, pesos, cita del anexo num. 2.1, requisitos, antecedentes, lo que más se pregunta, fechas Res. 11673) y preguntas frecuentes con FAQPage. La guía de áreas enlaza las 17 páginas de empleo.
  4. guias/index.html con las 4 tarjetas nuevas; sitemap.xml con las 4 páginas nuevas y lastmod de las 4 guías.
- CÓMO: /tmp/cce/seo/gen/gen.py y content.py, imágenes con mk.py y og.js (copias en herramientas/seo-docentes-niveles). JSON-LD validado; HTML de las secciones bien formado; sin errores de JS a 400 px; php -l sin errores.
- OJO: el banner del encabezado del sitio («desde $50.000 según tu cargo») sigue en todas las páginas, también en estas.

## 2026-12-13 (5) · Docentes: 140 casos nuevos de los tomos banco 2 a 4 y tanda 7, cada uno en su capítulo (cartilla.enc)
- POR QUÉ: Ariel subió 4 PDF con 140 casos situacionales (bancos 2, 3, 4 y tanda 7 psicotécnica). Buen contenido, pero clave B en 128 de 140 y la correcta siempre la opción más larga.
- QUÉ: cada caso al capítulo de su tema y nivel: base nor-conv 20, nor-1278 15, cc 15; pri esp-dpri 21, esp-prim 9, esp-pre 10; sec 2 o 3 por área (mat 3, len, ing, nat, qui, fis, soc, eco, fil, art, efi, tec 2; rel y eti 1; esp-fare 2); ori esp-ori 7; dir fd-gd 6, esp-rec 3, esp-coo 3, esp-dru 2. Todas con nuevo 2026-12-13 y CE_NUEVOS de esos 26 bloques. 102 distractores reescritos a mano (patch_*.py): la correcta es la más larga en 38/140. Letras «(A)» de las explicaciones cambiadas por el inicio de la opción, porque startQ baraja las opciones. Quitadas citas no verificadas (Lineamientos 2026, Res. 434 de 2020). Corregida la opción de esp-mat con «porque así lo sugirieron varios colegas del área».
- CÓMO: /tmp/cce/nv/build4.py e inject.py (copias en herramientas/docentes-tanda4) sobre cartilla.enc de ac4caba; d-doc* reserializados idénticos antes de editar; br-* al día; CE-PUB 50132192. Chromium: pri, sec, ori y dir cargan los conteos esperados (p. ej. esp-pre 50, esp-dpri 111, esp-ori 67, fd-gd 118) y el simulacro muestra 4 opciones a 400 px, sin errores.
- OJO: 30 explicaciones antiguas de la base todavía citan letras «(A)»; con el barajado no coinciden. Pendiente.

## 2026-12-13 (4) · Ebook «Concurso docente 2026: tu ruta, paso a paso» v6 (php.pak)
- POR QUÉ: la v5 (6 nov) estaba desactualizada: decía «cinco componentes» (el Anexo técnico, num. 2.1, dice cuatro), citaba el numeral 2.2 (es la psicotécnica), el cronograma mostraba los acuerdos como «por realizar» y las inscripciones con reserva para la 3.ª semana de noviembre, y la página 16 nombraba la DIAN.
- QUÉ: PDF v6 (Drive 1j2WmIRSEkbKe9yzbreYWOSPujOWbYeIk, público con enlace, carpeta EBOOKS). Cambios: p. 1, 2 y 16 «revisada el 13 de diciembre de 2026»; p. 4 cronograma: 20 oct y 21 oct (82 acuerdos y anexo) realizadas, «Estás aquí · 13 de diciembre», divulgación en curso, inscripciones CON reserva 23 nov 2026 a 15 ene 2027 (Res. 11673) abiertas, SIN reserva feb 2027 preliminar y sin fecha oficial; p. 12 «Tiene cuatro componentes; el cuarto va en dos partes» y «numeral 2.1»; p. 16 «Hoy hay cartillas para Procuraduría, CAR, ESE 2 y Docentes». descargar.php y _suscripcion.php ('doc') apuntan al PDF nuevo; la v5 1G3Q7Eyb2gA5mjfGytQluDHPDcOk2Hy-v queda en Drive sin usar.
- CÓMO: no existía el HTML fuente; se editó el PDF con PyMuPDF (redacción del texto viejo y texto nuevo en Inter/DejaVu Sans Mono), script en herramientas/agencia/ruta-docente-v6-patch.py. Revisadas las páginas renderizadas.
- ENLACES (pedido de Ariel): 103 enlaces. En cada página (2 a 16) «Ver en la página →» arriba a la derecha y el pie llevan a la página del tema en concursosdelestado.com (vacantes, fechas, empleos, simulacro, ebooks de soportes y de estudio, registro); «WhatsApp 316 698 2472» en el pie de cada página; el número de página vuelve al mapa (p. 2). Mapa de la p. 2: cada tema salta a su página del PDF. P. 2 suma bloque «Concursos del Estado: escríbenos» con botones de WhatsApp, sitio, correo y Facebook, y el enlace a la página de esta guía. Portada: WhatsApp y correo con enlace. Script herramientas/agencia/ruta-docente-v6-links.py.

## 2026-12-13 (3) · Docentes: fuentes propias por área en 29 capítulos (cartilla.enc)
- POR QUÉ: 29 capítulos de cargo (manual, funciones y específicos de pri, sec, ori y dir) compartían la misma lista genérica de 11 o 12 fuentes (estándares de matemáticas, lenguaje, inglés, sociales, filosofía...), así que el docente de religión veía la Guía 22 de inglés y el rector los lineamientos de matemáticas.
- QUÉ: cada capítulo conserva el núcleo común (CNSC, SIMO, Res. 3842 Anexo I, Decreto 1075 competencias y cargos) y suma solo lo de su área. Ejemplos: esp-mat → EBC Matemáticas 2006 + Lineamientos 1998; esp-rel → Decreto 4500 de 2006; esp-art → Documento 16; esp-efi → Documento 15; esp-fil → Documento 14; esp-tec → Guía 30; esp-nat → EBC Naturales 2004, Serie Guías 7 y DBA Naturales; esp-soc → EBC Sociales y Ciudadanas + Guía 6; primaria y preescolar → EBC 2006, DBA, Ley 115 arts. 21 y 23, Decreto 1421; orientador → Ley 1620, Ley 1098, Decreto 1421, Ley 1616 (y Ley 2025 en funciones); directivos → Ley 715, Decreto 1075, Ley 115, Decreto 1278. Mapa completo en herramientas/docentes-tanda3/fuentes.py. Solo se reutilizaron títulos y URL que ya estaban en la cartilla (ninguna URL nueva). Los capítulos que ya tenían lista propia (esp-dpri, esp-qui, esp-fis, esp-ori, nor-*, etc.) no se tocaron.
- CÓMO: /tmp/cce/gl/build3.py sobre cartilla.enc 098b36f. Verificado: fuera de `fuentes` los 5 scripts d-doc* quedan idénticos y el resto del HTML también; br-* al día (ninguna cambió: d-doc no está dentro de s-doc); CE-PUB 49903486. Chromium 400 px: orientador (fun-ori, man-ori), artística, religión, matemáticas y rector muestran su lista propia y no la Guía 22; sin errores.
- FALTA: PDF «ruta v5».

## 2026-12-13 (2) · Docentes: 286 preguntas pasan de 3 a 4 opciones y lección del trámite de la entrevista (cartilla.enc)
- POR QUÉ: pendiente del diagnóstico del 11 dic (286 preguntas con 3 opciones; el examen usa 4). La lección de entrevista no tenía el trámite del anexo (num. 6.4 a 6.6).
- QUÉ:
  1. 286 preguntas (254 enunciados distintos; fun-aula está en pri y sec) con una cuarta opción incorrecta escrita a mano para cada una (/tmp/cce/gl/d4.py y d4b.py, en herramientas/docentes-tanda2). Opciones barajadas con semilla por enunciado: correcta en 0:69, 1:77, 2:69, 3:71. Donde la correcta era la más larga, la opción nueva se alargó con una cola plausible: la correcta ya no es la más larga en ninguna de las 286. Ninguna explicación citaba letras, así que no hubo que reasignarlas.
  2. cc: lección nueva «Psicotécnica y entrevista · El trámite de la entrevista: citación, inasistencia y reclamaciones» (5 citas literales del anexo, verificadas contra el PDF) y 4 preguntas de caso al final del capítulo. CE_NUEVOS cc → 2026-12-13.
- CÓMO: /tmp/cce/gl/build2.py sobre cartilla.enc 8cb8f67; d-doc y los 4 d-doc-* reserializados idénticos antes de editar; br-* al día (ninguna requirió cambio); CE-PUB 49927259. Chromium 400 px: primaria, matemáticas, coordinador y orientador con 4 opciones y la lección visible, sin errores ni desbordes.
- FALTA: fuentes propias por área y PDF «ruta v5».

## 2026-12-13 · Docentes: glosario de 78 conceptos y 30 preguntas de lectura crítica y razonamiento; br-pgn regenerada (cartilla.enc)
- POR QUÉ: Ariel subió 6 PDF (volúmenes 1 a 5 y banco 1). La revisión (herramientas/agencia/docentes-revision-volumenes-2026-12-13.md) encontró errores, así que solo se usó lo verificado. Docentes no tenía glosario en el tronco común.
- QUÉ:
  1. Glosario: 78 conceptos en `conceptos` de los bloques base de d-doc (prueba 8, nor-1278 24, nor-conv 33, cc 4, lectura 9). Aparecen como tema «Conceptos y normas» al final de cada capítulo y alimentan el quiz del capítulo (glosItems). Cita literal solo cuando ya estaba verificada en la cartilla (normas.json, 351 citas) o tomada del Anexo técnico CNSC (numerales 1.2.6 y 2, nota 1); si no, solo la referencia. Corregido frente al PDF: asignación académica (preescolar y primaria = jornada escolar, 20 y 25 h; secundaria y media 22 h), Consejo Directivo, escuelas para padres.
  2. Banco 1: 30 preguntas al final del bloque «lectura» (215 → 245): 3 casos de 4 preguntas con texto, 1 caso de 3 con tabla (en texto) y 15 de razonamiento. Correctas repartidas (A 8, B 8, C 7, D 7, semilla 2612); se alargó una incorrecta con una cola plausible donde la correcta era la más larga; letras de los descartes reasignadas. Corregidos: ítem 28 (asignación de 20 h en primaria → docente de secundaria con 22 h) y distractor D del ítem 24.
  3. CE_NUEVOS: lectura, prueba, nor-conv, nor-1278 y cc → 2026-12-13.
  4. br-pgn REGENERADA: no coincidía con s-pgn; la lección «minero-energético» publicada el 13 dic (commit c0631ee) NO llegaba a los clientes de Procuraduría. Las otras tres copias br-* coinciden con su fuente.
  5. CE-PUB recalculado (49892782); el marcador anterior (49152616) estaba desfasado y el servidor leía el archivo completo.
- CÓMO: /tmp/cce/gl/build_final.py (glos.py, banco.py, normas.json) sobre cartilla.enc HEAD. d-doc reserializado idéntico antes de agregar; fuera de d-doc, CE_NUEVOS, br-pgn y CE-PUB todo idéntico (comprobado). Chromium 400 px con primaria, química, rector y orientador: glosario visible, caso con tabla correcto, sin errores ni desbordes.
- PARA LA OTRA IA: REGLA, tras editar s-* regenerar su br-* (base64 de brotli calidad 11) y recalcular CE-PUB. El tema «Conceptos y normas» quedó antes de «Fuentes y normas» en los capítulos base (el índice de «Fuentes» se corre uno).
- FALTA (tanda 2): lecciones de entrevista y psicotécnica con el anexo (num. 2.2 y 6) y tabla real de antecedentes por cargo; luego 286 preguntas de 3 opciones, fuentes por área y PDF «ruta v5».

## 2026-12-13 · Ebook «Tus documentos también compiten» v2 (php.pak)
**Qué:** ilustraciones 3D (degradados, brillos, vidrio), página de tabla de contenido con enlaces a cada página, «Volver al índice» en el pie y marcadores PDF; 18 páginas. descargar.php y _suscripcion.php ('sop') apuntan al nuevo PDF de Drive 1l3Mq3jMEELiSupKuzVObr-KxVcm-mEr7 (público con enlace). El anterior 1dI87g3bPD5Ced0u0pNrGMlHOdGurdUq3 queda en Drive sin usar.

## 2026-12-13 · Procuraduría: lección minero-energético (cartilla.enc)
**Qué:** en s-pgn, capítulo TERR, nueva lección «Temas misionales de vigilancia preventiva (III): minero-energético» (Ley 685 de 2001, título y Registro Minero Nacional, ANM, PTO y licencia, zonas excluidas y páramos Ley 1930/2018, consulta previa, art. 306 y 307 Código de Minas, art. 338 C.P., regalías Ley 2056/2020, energía Leyes 142/143, CREG, Superservicios, UPME, Leyes 1715/2014 y 2099/2021, ANH) y 2 casos con 8 preguntas de 4 opciones.
**Por qué:** compromiso con cliente Asesor 1AS-19 (Lucas) que pidió reforzar minero-energético.

## 2026-12-12 · Chat Rocky deja de ofrecer DIAN (php.pak)
**Qué:** acceso/chat_core.php: la ficha de DIAN ahora dice que el concurso terminó y no se vende (quien compró sigue con su código hasta el vencimiento; ofrecer Procuraduría, Docentes, CAR y ESE 2); se quitaron los precios DIAN, el requisito de manual/indicadores, la fecha de la prueba DIAN, «dian» de los códigos de pago [[IRPAGAR|...]] y la nota de DIAN tras el botón. Los resultados de búsqueda de cargos DIAN salen marcados «concurso terminado: ya NO se vende». php -l OK.
**Por qué:** DIAN se acabó (Ariel, 12-dic).

## 2026-12-12 · DIAN deja de venderse (sitio.pak)
**Qué:** pagar.html ya no ofrece DIAN: se quitó la opción del selector, los enlaces viejos ?c=dian abren Procuraduría, el respaldo de niveles usa pgn y el buscador de cargos de la página excluye los cargos DIAN. Se quitó «DIAN 2676» del menú Concursos (escritorio y móvil) en 1.042 páginas. /dian muestra un aviso: el concurso terminó, los códigos vigentes siguen funcionando hasta su vencimiento, con enlaces a Procuraduría, Docentes, CAR y ESE 2; los botones de pago de DIAN quedan ocultos.
**Por qué:** Ariel confirmó que DIAN se acabó; el 11-dic alguien abrió un pago DIAN en Wompi.
**Pendiente:** wompi.php (solo servidor) todavía acepta concurso=dian si alguien arma el pago a mano; el chat (chat_core.php) y el simulacro DIAN siguen existiendo.

## 2026-12-11 · Ebook gratis «Tus documentos también compiten» en la web (sitio.pak, php.pak)
- POR QUÉ: la competencia (ETE Group) usa la revisión documental como gancho; este ebook da gratis la misma información, basada en el Anexo técnico.
- QUÉ:
  1. Página nueva /guias/ebook-soportes-docente (copia del formato de la guía de estudio): formulario con ebook "sop", concurso DOC, imágenes og-ebook-sop*.png.
  2. Tarjeta en /guias/ y entrada en sitemap.xml.
  3. php.pak: catálogo 'sop' en descargar.php y _suscripcion.php (entrega por enlace público de Drive 1dI87g3bPD5Ced0u0pNrGMlHOdGurdUq3), mensaje de envío por correo en _suscripcion.php y confirmar.php, cm_dl_url acepta 'sop', y el chat ahora habla de cinco ebooks.
- CÓMO: herramientas/ebook-soportes-docente (fuente y PDF); /tmp/cce/eb2/patch.py. php -l sin errores; página probada en móvil sin scroll horizontal.

## 2026-12-11 · Docentes: reescritura de opciones en los bloques de cada nivel (cartilla.enc)
- POR QUÉ: en 172 preguntas de los bloques propios de primaria, secundaria, orientador y directivos la opción correcta era notablemente la más larga.
- QUÉ: se acortó la opción correcta (la explicación que traía pegada sigue en el campo «e»). Quedan 0 con la correcta más de 8 caracteres sobre la siguiente.
- RESULTADO: la correcta es la opción más larga en el 27 % (primaria y secundaria), 28 % (orientador) y 24 % (directivos), cerca del azar; antes era 46 %.
- CÓMO: /tmp/cce/doc/nuevas/master6.py (rew3.py, rew4.py) sobre a4da5fb. Probado en navegador.

## 2026-12-11 · Docentes: 10 casos de comprensión lectora y reescritura de opciones en el tronco común (cartilla.enc)
- POR QUÉ: la prueba real presenta textos con varias preguntas; y en el tronco común la opción correcta era a menudo la más larga.
- QUÉ:
  1. Bloque «lectura»: 10 casos con texto (circular, informe, columna, artículo del SIEE, relato, datos de matrícula, aviso, texto expositivo, carta, infografía) con 4 preguntas cada uno, usando el campo «caso» (se muestra en recuadro con «pregunta N de 4»). Textos originales. Lección nueva «Comprensión lectora · Cómo resolver casos con texto». 175 → 215 preguntas.
  2. Tronco común: 108 preguntas antiguas reescritas (se acortó la correcta o se alargaron las incorrectas). Quedan 0 con la correcta notablemente más larga (más de 8 caracteres sobre la siguiente).
- RESULTADO: primaria 785, secundaria 1.211, orientador 641, directivos 712 preguntas. Probado en navegador (simulacro por capítulo muestra el caso).
- CÓMO: /tmp/cce/doc/nuevas/master5.py sobre 2ca1637.
- FALTA: 172 preguntas con el sesgo en los bloques de cada nivel (36 pri, 98 sec, 14 ori, 24 dir).

## 2026-12-11 · Docentes: química, física, sociales, inglés, artes, ed. física, religión, filosofía, tecnología y economía; rebalanceo de respuestas (cartilla.enc)
- POR QUÉ: segunda parte del diagnóstico del 11 dic: química y física son empleos aparte en la OPEC y tenían unas 5 preguntas propias; sociales, inglés y varias áreas de secundaria estaban por debajo de 30; la letra D casi no era respuesta correcta.
- QUÉ:
  1. Bloques nuevos esp-qui y esp-fis (1 lección + 30 preguntas cada uno), registrados en NV doc-sec, doc-todos y ESP de Química y Física.
  2. Preguntas nuevas: esp-soc 11 → 35; esp-ing 27 → 52; esp-art 85 → 107 (plásticas y escénicas); esp-efi 15 → 30; esp-rel 15 → 29; esp-fil 15 → 30; esp-tec 15 → 30; esp-eco 9 → 29.
  3. Rebalanceo: en 1.028 preguntas antiguas se cambió de lugar la opción correcta para repartir A/B/C/D por bloque; se omitieron 8 que dependen del orden («todas las anteriores») o que citan la letra en la explicación.
  4. CE_NUEVOS para los bloques tocados (2026-12-11).
- RESULTADO: secundaria 961 → 1.171 preguntas. Probado en navegador (química, física, inglés, sociales, artes plásticas, religión, tecnología, económicas, matemáticas); sin errores.
- CÓMO: /tmp/cce/doc/nuevas/master2.py, master3.py y master4.py sobre cartilla.enc 559413e.
- FALTA: reescribir las 624 preguntas antiguas en que la correcta es la opción más larga.

## 2026-12-11 · Docentes: lectura crítica y razonamiento (+110), saber disciplinar de primaria (+90), preescolar (+25) y casos del orientador (+60) (cartilla.enc)
- POR QUÉ: el diagnóstico del 11 dic mostró que lectura crítica y razonamiento cuantitativo (2 de los 4 componentes de la prueba de aptitudes, comunes a todos) tenían 65 preguntas; primaria y preescolar (los empleos con más vacantes) tenían 32 preguntas disciplinares, y el orientador recibía menos contenido que primaria y secundaria pagando más.
- QUÉ:
  1. Bloque «lectura» del tronco común: 65 → 175 preguntas; 2 lecciones nuevas (falacias y sesgos en textos escolares; tasas, puntos porcentuales, conteo y probabilidad).
  2. Bloque nuevo esp-dpri «Tu saber disciplinar en primaria» (4 lecciones, 90 casos: matemáticas, lenguaje, ciencias, sociales). Registrado en NV doc-pri, doc-todos y ESP «Docente de primaria».
  3. esp-pre: 15 → 40 preguntas y lección «Las actividades rectoras y las dimensiones del desarrollo».
  4. Bloque nuevo esp-ori «Casos del orientador» (3 lecciones, 60 casos). Registrado en NV doc-ori, doc-todos y ESP «Docente orientador» (nueva clave).
  5. CE_NUEVOS: esp-dpri, esp-ori, lectura, esp-pre (2026-12-11).
- Preguntas nuevas: situacionales, posición de la correcta balanceada (A/B/C/D) y sin que la correcta sea la opción más larga.
- RESULTADO por nivel: primaria 520 → 745 preguntas; orientador 431 → 601; secundaria 851 → 961; directivos 562 → 672. Probado en navegador con los cargos Docente de primaria, preescolar y orientador; sin errores.
- CÓMO: /tmp/cce/doc/nuevas/master.py sobre cartilla.enc 71a3b8a.
- FALTA: química y física, más sociales e inglés, rebalancear las preguntas antiguas, corregir el PDF «ruta v5».

## 2026-12-03 · Noticia: el procurador anuncia la prueba escrita del concurso PGN para el 17 de abril de 2027 (sitio.pak)
- POR QUÉ: en un evento público de la Procuraduría (lanzamiento de SIGMA) el procurador Gregorio Eljach anunció la fecha; Ariel compartió el video. Aún no hay aviso oficial en el portal (último aviso: consolidado del 30 de nov.; última norma: Res. 298 del 28 de oct.).
- QUÉ: noticia nueva guias/noticia-procuraduria-prueba-escrita-17-abril-2027 (+ og-...png), atribuida al procurador y con la aclaración de que falta la citación oficial; hero del índice de noticias; aviso de actualización en la noticia de la lista definitiva; procuraduria.html y curso-concurso-procuraduria-2026 cambian «mayo de 2027» por el anuncio del 17 de abril (plan de estudio ahora «unas 19 semanas»); sitemap lastmod 2026-12-03.
- También en el curso: el FAQ «diez preguntas de muestra» pasó a «simulacro gratis de 30 preguntas» (era lo único que quedaba con 10 preguntas).
- CÓMO: herramientas/noticias/mknot_pgn_prueba.py sobre el sitio.pak vigente (66717f0); 1.439 entradas (2 nuevas). Imagen FB en /tmp/cce/fb/pgn-prueba.
- FALTA (Ariel): pedir indexación en Search Console de la noticia nueva.

## 2026-12-03 · Procuraduría: auditoría de ejes (limpieza, ejes vacíos), capítulo 29 «Temas técnicos especializados» y Código de Integridad III (cartilla.enc)
- POR QUÉ: auditoría de los 666 cargos frente al Manual de Funciones v10: 74 ejes sin lecciones en 58 cargos y 62 ejes con texto pegado del PDF (pies de página «www.procuraduría.gov.co… N de M», nombres de dependencias tras el punto). 517 cargos coinciden exactamente con el manual.
- QUÉ: módulo nuevo pgn_ux_zzzzzzzzzzzzzzzzzzzzzzzzz_tecn.js (va justo después de ..._coac.js):
  1. Limpia c.esp al cargar (quita URL, paginación y dependencias pegadas; no toca «Conocimientos específicos del área disciplinar. En temas de…»; en ejes revueltos con «•» solo quita la URL).
  2. ITEMLES (registradas con setTimeout 0, porque algunas lecciones las agregan módulos posteriores como docs13): selección de personal, evaluación del desempeño, normas de documentos, bienes de interés cultural, estructura PGN, defensa jurídica, solución de conflictos, medición de procesos, rediseño institucional, ciencias políticas, gestión administrativa, Código de Integridad.
  3. Capítulo TECN (n 29): topografía y planos; instalaciones eléctricas y UPS; gestión de la seguridad; dactiloscopia, documentología, grafología y criminología; bibliotecología; bienes muebles e inmuebles; responsabilidad social; telefonía IP. 11 diagramas, 7 casos (21 preguntas). Wrappers de PSC y course: cada cargo solo ve las lecciones TECN que pide su eje (otro módulo expande cada eje a todo su capítulo).
  4. Lección «Código de Integridad (III): cómo se institucionaliza la integridad» en el capítulo que tiene «los nueve valores» (ANTIC), con diagrama y 1 caso.
- RESULTADO: ejes vacíos 74 → 0; texto pegado 62 → 0. Sin errores.
- PENDIENTE: 54 cargos con ejes revueltos por PDF de varias columnas (1AS-19, 3PU-18, 3PU-17, 3PU-15, 3PJ…); se necesitan los PDF oficiales de esas convocatorias.

## 2026-12-03 · Procuraduría: capítulo 28 «Cobro coactivo» y lección II del manual contable FI-M-01 (cartilla.enc)
- POR QUÉ: Ariel compartió el Manual de Cobro Coactivo (JU-M-01 v2, 2022) y el manual contable (FI-M-01 v3). El cobro coactivo solo aparecía como eje o función, sin lecciones (caía en Disciplinario o Comunicación), y del FI-M-01 solo había una lección (marco, cadena presupuestal y reintegros).
- QUÉ: módulo nuevo pgn_ux_zzzzzzzzzzzzzzzzzzzzzzzzz_coac.js (va justo después de ..._comu.js). Capítulo COAC (n 28, 💰): 7 lecciones con etiqueta nuevo (qué es y quién lo hace, trámites iniciales y persuasiva, mandamiento y notificación, cautelares e inembargabilidad, excepciones/recursos/prescripción, liquidación/avalúo/remate/terminación, conceptos y mapa), 9 diagramas, 7 casos con 21 preguntas, 10 de repaso y 4 fichas. En FIN: lección «Manual contable de la Procuraduría (II): cuentas por cobrar, deterioro, litigios, activos y reportes» con 2 diagramas y 2 casos (6 preguntas).
- Mapeo: ITEMLES y mapItem para /coactiv|cobro persuasivo|jurisdicción coactiva|cartera/ → COAC (quita COMU si caía ahí); /contab|estados financieros|cuentas por cobrar|deterioro|provisiones/ → las dos lecciones del FI-M-01; PSC agrega COAC completo a las convocatorias con «coactivo» en ejes o funciones.
- Nota: la postura admisible del 70 % se tomó del CGP, art. 448 (el manual no la trae). La lista de excepciones del manual salta el numeral 5; en la lección se enumeran sin números.
- CÓMO: /tmp/cce/coac (data.py, diag2.py, build.py). Probado: sin errores; «Cobro coactivo» → COAC; convocatoria 59 (con coactivo en funciones) tiene COAC en su alcance; géneros periodísticos sigue en COMU y enfoque de género en DDHH.

## 2026-12-03 · Procuraduría: lecciones de imagen institucional, vocería y lineamientos de comunicación en el capítulo 27 (cartilla.enc)
- POR QUÉ: Ariel compartió la Política de Operación del Proceso de Comunicación de Función Pública y preguntó si la Procuraduría tiene algo así. No publica una política igual, pero sí el Manual de Identidad Visual Institucional (2025-2029) y la Circular 002 de 2021 de vocería; la función 5 del 3PU-15 es apoyar la revisión de piezas.
- QUÉ: capítulo COMU pasa de 17 a 19 lecciones. Lección 17 «La imagen institucional y la vocería en la Procuraduría» (papel de la Oficina de Prensa, logo, mínimo 50 mm o 142 px, área de reserva, usos indebidos, cobranding, colores #063853/#FFE601/#E3201B, tipografías, zona segura en video, invitaciones, Circular 002 de 2021). Lección 18 «Cómo se organiza la comunicación en una entidad pública» (modelo Función Pública v6 2024, citado como tal: plazos, fondo y forma, voceros, intranet, pantallas, boletín, foto y video con celular). 4 diagramas nuevos (16 en total) y 4 casos con 12 preguntas (15 casos, 45 preguntas). El mapa de conceptos pasa a ser la lección 19.
- Mapeo: ITEMLES de oficina de prensa, comunicación organizacional/pública y área disciplinar incluyen las lecciones 17 y 18; COMRX y la regla de comunicación abarcan «comunicación y medios», «comunicación estratégica» e «imagen institucional» (convocatorias 1098 y 1202 ya caen en COMU).
- CÓMO: /tmp/cce/comu (comu_data.py NUEVAS2/CAS3, diag.py D2, build.py); se reemplazó el módulo pgn_ux_..._comu.js publicado en d6f286c. Probado: sin errores, ejes de la 114 con lecciones.

## 2026-12-03 · Procuraduría: capítulo 27 «Comunicación pública y periodismo» y datos de la convocatoria 114 (cartilla.enc)
- POR QUÉ: una clienta de la convocatoria 114 (Profesional Universitario 3PU-15, Oficina de Prensa) reportó que «Manejo de géneros periodísticos» mostraba 21 lecciones de Derechos Humanos: la regla KW de DDHH /g[ée]nero/ atrapaba «géneros periodísticos» y no había capítulo de comunicaciones. Además «Prensa escrita», «Producción audiovisual» y «Conocimientos específicos del área disciplinar» salían vacíos.
- QUÉ: módulo nuevo pgn_ux_zzzzzzzzzzzzzzzzzzzzzzzzz_comu.js (va justo después de ..._intarg.js). Capítulo COMU (n 27): 17 lecciones con etiqueta nuevo (Oficina de Prensa, géneros I a IV, institucionales, prensa escrita I y II, audiovisual I y II, canales digitales I y II, límites legales, organizacional y pública, vocería y crisis, conceptos), 14 diagramas SVG en línea (mapas conceptuales, flujos, pirámide invertida, semáforo de publicación, ciclo de crisis, partes de la pieza escrita, formatos de video, embudo de métricas), 11 casos con 33 preguntas, 10 de repaso y 4 fichas.
- Normas literales: DL 262 de 2000 art. 14; Constitución arts. 20 y 74; Ley 1952 art. 115; Ley 1474 art. 10; Ley 23 de 1982 art. 31; Ley 1098 art. 47 num. 8.
- Mapeo: la regla DDHH pasa a g[ée]nero(?!s? period); mapItem quita DDHH en «géneros periodísticos»; ITEMLES para géneros, prensa escrita, audiovisual, canales digitales, oficina de prensa, comunicación organizacional/pública y «área disciplinar» (este último solo si la convocatoria tiene ejes de comunicación); PSC agrega COMU completo a esas convocatorias.
- Convocatoria 114: requisitos, equivalencias, propósito, 11 funciones y ejes tomados del formato oficial versión 3 (Res. 212 de 2026). La cartilla tenía los del Manual de Funciones v10 (cambia el requisito de estudio). Transcripción en Drive: PGN-convocatoria-114-2026-3PU-15-Oficina-de-Prensa.md (carpeta CONCURSO PROCURADURIA).
- CÓMO: /tmp/cce/comu/build.py (+ comu_data.py, diag.py) genera module.js; probado en arnés: los 6 ejes con lecciones (géneros 5, audiovisual 3, prensa 5, digital 5, Estado 4, área disciplinar 14), «Enfoque de género» sigue en DDHH, sin errores de página.
- PENDIENTE: otras convocatorias de Procuraduría podrían tener la misma diferencia entre Manual v10 y el formato oficial; se necesitan sus PDF para revisarlas.

## 2026-12-02 · Pagos: respaldo cuando el aviso de Wompi no llega (sitio.pak + wompi.php del servidor)
- POR QUÉ: el antibots de HostGator bloquea a veces el aviso (webhook) de Wompi; el pago queda aprobado en Wompi pero el cliente no recibe código ni correo.
- pagar.html: al volver de Wompi, la consulta de estado envía también el id de transacción que Wompi pone en la URL (?id=…) como &tx=.
- acceso/wompi.php (archivo solo del servidor, Ariel lo sube a mano): la lógica de aprobación pasó a la función wp_procesar() (la usan el evento firmado y el respaldo, sin duplicar códigos). En la consulta de estado, si el pedido sigue PENDING y llega tx, el servidor pregunta a Wompi GET /v1/transactions/{id} (production o sandbox según la llave pública) y aprueba solo si la referencia, el estado APPROVED y el monto en COP coinciden. Máximo una consulta cada 15 s por pedido. Log: "APPROVED (consulta)".
- Probado en local con datos simulados: aprueba, rechaza monto distinto y no duplica si después llega el evento.

## 2026-12-02 · Ebook docente actualizado a 31.211 vacantes (php.pak)
- POR QUÉ: el PDF "Concurso docente 2026: tu ruta, paso a paso" seguía con las cifras del corte del 14 de oct. (31.163) y el sitio ya dice 31.211.
- QUÉ: PDF v5 con 31.211 vacantes, 2.259 reservadas, 29.214 cargos docentes, Rector 677, Director Rural 40 y "corte 19/11/2026" (portada, p. 3 y p. 7; números reescritos con PyMuPDF en Lora/Inter, mismo diseño). Subido a Drive (id 1G3Q7Eyb2gA5mjfGytQluDHPDcOk2Hy-v, carpeta de ebooks, cualquiera con el enlace) y cambiado el enlace en _suscripcion.php (correo) y descargar.php (link de descarga). El PDF anterior (1ZljnKDV…) queda en Drive sin uso.

## 2026-12-02 · Concursos al día con la CNSC: Docentes 31.211 vacantes, ESE 2, EON 2026, Territorial 12 y Distrito Capital 7 (sitio.pak)
- POR QUÉ: revisión de los micrositios de la CNSC (2 dic.). Docentes ajustó la OPEC el 19 de nov. (Acuerdos 324 y 325) y el sitio seguía con 31.163; varias páginas de concursos tenían notas vencidas o equivocadas.
- Docentes: 31.163 → 31.211 vacantes, 2.255 → 2.259 reservadas y 28.908 → 28.952 sin reserva en docentes, docentes-vacantes, docentes-empleos, docentes-fechas, ebook-concurso-docente, la noticia de inscripciones y noticias-concursos; aviso de actualización en docentes y docentes-vacantes. Riohacha 28 → 76 (70 sin reserva, 6 reservadas) en su página, en La Guajira (389 → 437, 29 → 33 reservadas) y en la tabla nacional, con nota de que la tabla por empleo es la del corte del 14 de oct. Malambo: la vacante de Director Rural pasa a Rector; Atlántico sin la fila de Director Rural y Rector 51 → 52; totales nacionales Rector 676 → 677 y Director Rural 41 → 40 (páginas de empleo, lista de empleos y datos del buscador).
- ESE 2: la novedad dice que las respuestas del certificado de discapacidad se publicaron el 27 de nov. (antes "publica").
- Entidades del Orden Nacional 2026: se corrigió la novedad, que hablaba de listas de elegibles y pruebas de ejecución que no son de este proceso; ahora dice que sigue (Res. 10556 del 16 sep. 2026) y que la CNSC contrata la universidad; sin fechas.
- Territorial 12: inscripciones cerradas; VRM aplazada (Res. 10880 del 30 sep. 2026) y se reanuda desde el 1 de enero de 2027.
- Distrito Capital 7: es DC 7 y Territorial 14 (PS 2833 a 2883 de 2026); inscripciones aplazadas al primer trimestre de 2027 (Res. 10583 del 17 sep. 2026).
- CÓMO: /tmp/seo/patch2.py y patch3.py sobre el sitio.pak vigente (28a8835); mismas 1.437 entradas. Sitemap lastmod 2026-12-02 en las páginas tocadas.
- PENDIENTE: la tabla por empleo de Riohacha y La Guajira sigue con el corte del 14 de oct. hasta tener la distribución de las 48 vacantes nuevas.

## 2026-12-02 · SEO: títulos y descripciones de páginas con mucho alcance y pocos clics, noticias actualizadas y simulacro de 30 (sitio.pak)
- POR QUÉ: en Search Console (3 al 30 de nov.) varias páginas salían mucho en Google pero casi nadie entraba (CTR de 0,8 % a 4,1 %), y algunas noticias tenían datos vencidos. Además, la página del curso de Procuraduría ofrecía "10 preguntas gratis" (regla: siempre el simulacro gratis de 30 preguntas).
- Títulos y descripciones nuevos (title, description, og y JSON-LD, dateModified 2026-12-02): docentes-fechas (1.937 impresiones, 2,7 %), docentes-empleo-docente-orientador (798, 4,1 %), guia-procuraduria-2026 (820, 1,3 %), noticia DIAN resultados 20 nov (1.181, 0,8 %), noticia DIAN reclamaciones 27 nov (442, 1,4 %), noticia Procuraduría cronograma (423, 0,9 %) y noticia DIAN acceso a pruebas.
- Avisos «Actualización» (caja amarilla) en las noticias vencidas, con enlace a la noticia vigente: DIAN resultados y DIAN reclamaciones → jornada del 6 de dic.; Procuraduría cronograma → lista definitiva publicada.
- Noticia DIAN acceso a pruebas: la fecha ya está anunciada (aviso CNSC 27 nov.): jornada domingo 6 de dic., puertas 7:30-8:30 a. m., complemento de reclamación 7 o 9 de dic. (el 8 es festivo); la citación ya está en SIMO «Alertas». También se actualizó su tarjeta en noticias-concursos.
- Guía Procuraduría: la lista definitiva "se publicó" el 30 de nov. (antes "se publica"), cómo consultar (Mi Cuenta → «Ver mi estado en el concurso»; en el PDF solo por número de registro), línea de tiempo con el 30 de nov. cumplido y FAQ al día.
- Curso Procuraduría: botón «Prueba 10 preguntas gratis» (/procuraduria) → «Simulacro gratis de 30 preguntas» (/guias/simulacro-procuraduria).
- Sitemap: lastmod 2026-12-02 en las 9 páginas tocadas.
- CÓMO: /tmp/seo/patch.py sobre el sitio.pak vigente (7506281); verificado: mismas 1.437 entradas, solo cambian los 10 archivos listados.
- FALTA (Ariel): pedir indexación en Search Console de estas páginas y de las nuevas (curso Procuraduría, lista definitiva, ejes temáticos).

## 2026-11-27 · Noticia: DIAN 2676, jornada de acceso a pruebas (sitio.pak)
**Qué:** nueva noticia guias/noticia-dian-2676-acceso-a-pruebas-ver-tu-examen.html (con imagen og propia): quién puede ir, ciudad y citación en SIMO («Alertas»), horario (7:30 apertura, 8:00 inicio, 8:30 cierre de puertas, 10:30 fin), material que se entrega, documentos válidos, elementos permitidos y prohibidos, acuerdo de confidencialidad y plazo de 2 días hábiles para completar la reclamación. Se vuelve la principal en noticias-concursos (la del cierre de reclamaciones pasa a «Últimas noticias»), se enlaza desde dian.html bajo el título y se agrega al sitemap.
**Por qué:** la CNSC publicó en noviembre la Guía de Orientación al Aspirante para el acceso al material de las pruebas escritas del Proceso DIAN 2676 (Claudia pidió la noticia). La guía no trae la fecha de la jornada; la noticia lo dice así.

## 2026-11-27 · Mensajes de WhatsApp de las páginas de cargos: precio nuevo y número del cargo (sitio.pak)
**Qué:** en 845 páginas (cargos de Procuraduría, CAR, ESE 2 y Docentes, y páginas de concursos) el botón de WhatsApp «quiero mi cartilla» decía «Precio de referencia» con el valor viejo ($40.000 a $55.000). Ahora dice el precio nuevo (+$10.000, 2.418 enlaces). En Procuraduría el mensaje lleva «Convocatoria N-2026» cuando la página es de un solo empleo (1.138 enlaces); si la página agrupa varias convocatorias termina con «Mi número de convocatoria es: » para que la persona lo escriba (439). En CAR, ESE 2 y Docentes termina con «Mi OPEC es: » (841). En el buscador (inicio, Procuraduría, DIAN, CAR, Docentes) el mensaje de «Pedir acceso» incluye la convocatoria u OPEC del resultado (x.k).
**Por qué:** un cliente escribió desde la página de Asesor 1AS-19 con «Precio de referencia: $55.000» (el real es $65.000) y sin el número de su cargo. El script del aumento no tocó estos precios porque en los enlaces van codificados («%2455.000»).
**Para la otra IA:** al cambiar precios, buscar también la forma codificada en URL (%24NN.000) de los enlaces de WhatsApp.

## 2026-11-26 · Ejes temáticos Procuraduría: datos dentro de la página (sitio.pak)
**Qué:** los datos del buscador (380 cargos, 84 ejes) pasan de concursos/ejes-procuraduria.json a un bloque <script type="application/json" id="ejp-data"> dentro de concursos/ejes-tematicos-procuraduria.html; se borra el .json.
**Por qué:** al publicar, el servidor respondió 403 a los archivos .json (también a rocky-idx.json), así que el buscador no cargaba. El script /tmp/ejp/extract.py sigue generando el mismo JSON; ahora se inserta en la página.

## 2026-11-26 · Nueva página «Ejes temáticos Procuraduría 2026» (sitio.pak)
**Qué:** concursos/ejes-tematicos-procuraduria.html (con letrero NUEVO): buscador por número de convocatoria (234 o 234-2026, coincidencia exacta), código (4SU-11), denominación o dependencia, con filtro por nivel; al tocar un cargo muestra su convocatoria, nivel, precio, ejes (prioridad alta marcada) y los títulos de las lecciones de cada eje, con botones de pago, página del cargo y simulacro. Enlace directo por cargo con #slug. Los datos (380 cargos, 84 ejes) van dentro de la página (ver la entrada siguiente) y salen de las páginas de cargos de cargos/procuraduria/ (las 49 páginas generales o de redirección no se incluyen). También: tabla de pesos (Res. 108 de 2026), ejes comunes por nivel, preguntas frecuentes con FAQPage, sitemap y enlaces desde /concursos/, /procuraduria, la Guía Completa y las guías de ejes y material de estudio. Además, pagar.html y la Guía Completa decían «acceso hasta el día del examen»; ahora dicen «hasta un mes después de la prueba escrita», como los términos de uso.
**Por qué:** Claudia pidió una página «Ejes temáticos Procuraduría» en Concursos con buscador. Lo del acceso se corrigió porque contradecía los términos y el agente de WhatsApp lo estaba repitiendo.
**Para la otra IA:** si cambian las lecciones de un cargo de Procuraduría, hay que regenerar concursos/ejes-procuraduria.json (script /tmp/ejp/extract.py lee los bloques «Ejes temáticos de este cargo» de cada página).

## 2026-11-26 · Buscador: Procuraduría por número de convocatoria (sitio.pak)
**Qué:** en los datos del buscador (index.html y procuraduria.html) la etiqueta «Empleo 1107» / «Empleos 1107, 1108» pasa a «Convocatoria 1107-2026» / «Convocatorias 1107-2026, 1108-2026». La búsqueda por convocatoria acepta las dos etiquetas (dian, docentes y CAR también). En el inicio, un número de 1 a 4 cifras muestra primero el cargo de Procuraduría con esa convocatoria exacta y después las OPEC que lo contienen (antes «234» solo traía OPEC de CAR como 253234). Texto de ayuda del buscador: «Escribe el nombre del cargo, su código, la OPEC o el N.º de convocatoria».
**Por qué:** Claudia vio que en los resultados de Procuraduría no aparecía la OPEC. En ese concurso no hay OPEC (no es de la CNSC): el identificador es el número de convocatoria, que es el que la gente conoce (ej. 234-2026).

## 2026-11-26 · Términos de uso y precios que terminaban frase (sitio.pak, cartilla.enc)
**Qué:** terminos.html, sección 7: precios completos y correctos (DIAN, CAR y ESE 2 50/55/60; Procuraduría 50/50/55/60/65/65; Docentes 50/55/60/65; Plan Plus +$20.000); el párrafo «Vigencia de los valores (promoción) … hasta el 20 de noviembre» se cambia por «rigen desde el 26 de noviembre de 2026; los pagos anteriores conservan su valor y vigencia»; fecha de actualización 26-nov-2026. concursos/ese-2.html: «profesional $50.000.» → $60.000. index.html: se quita «Valores promocionales hasta el 20 de noviembre de 2026.». cartilla.enc (admin, mismo largo, CE-PUB sin cambio): «asesor y ejecutivo $55.000.» → $65.000 y «profesional $50.000. Cuéntame» → $60.000.
**Por qué:** el script del aumento no tocaba un precio seguido de punto final («$50.000.»), así que en esos textos quedaron cifras viejas mezcladas con nuevas. Se encontró al revisar las políticas y condiciones a pedido de Claudia; se auditó todo el sitio comparando, página por página, los precios antes y después, y no queda ningún otro caso.
**Para la otra IA:** si haces reemplazos de precios con regex, no excluyas el punto final: usa (?!\d)(?!\.\d) en lugar de (?![.\d]).

## 2026-11-26 · Ebooks gratis: se entregan con el enlace de Google Drive (php.pak)
**Qué:** _suscripcion.php: el correo del ebook trae el botón con el enlace directo de Drive (sin vencimiento) y ya no adjunta la copia del servidor; se quitó «el enlace funciona por 30 días». descargar.php: los enlaces firmados (los ya enviados y el botón de la página tras suscribirse) registran la descarga y redirigen a Drive; ya no sirven el PDF desde ce_data/ebook. Enlaces (Drive, «cualquiera con el enlace puede ver»): Procuraduría v4 1Syp6LOhI-kDCIngz4OWk709j7eH5RpWi, comportamentales 1f9aqyP_fId4nFIvk7WBhMn4SpGBhgr9g, docente v4 1ZljnKDV_TjEV-5UV0Wrz8NJV8IjGglPT, guía de estudio docente v2 1euUccBAxlmde8ABlr8PXrexvVR_YJIiJ.
**Por qué:** Claudia pidió entregar los ebooks con el enlace del Drive para no tener que subir los PDF al servidor cada vez que cambian.
**Para la otra IA:** para actualizar un ebook, sube la versión nueva a Drive (compartida con enlace) y cambia su ID en ce_ebooks() de _suscripcion.php ('d') y en $EB de descargar.php ('u'). Los archivos de ce_data/ebook ya no se usan.

## 2026-11-26 · Buscadores, pago de Docentes, barra «Desbloquear» y ebooks con precios nuevos (sitio.pak, php.pak)
**Qué:** (1) Buscador de cargos (inicio, Procuraduría, DIAN, CAR, Docentes): si la búsqueda nombra un concurso (CAR, ESE, DIAN, Procuraduría/PGN, docente, hospital, corporación) y el filtro de concurso está en «Todos», se filtra por ese concurso y la palabra se quita de la búsqueda. Antes «CAR técnico» traía cargos DIAN de «Cartera» y «ESE profesional» traía asesores de Procuraduría («asESEsor»). (2) pagar.html, función mapN: los enlaces «Pagar en línea» de Docentes (…?c=doc&nivel=Directivo docente) ahora abren con el nivel correcto; antes todos caían en Preescolar y primaria y mostraban $50.000 para rector, orientador o secundaria. (3) acceso/lib.php: la barra «Desbloquear · desde $40.000» de las lecciones gratis pasa a $50.000. (4) descargar.php: los enlaces de respaldo de los ebooks apuntan a las copias nuevas en Drive (Procuraduría v4, Docente v4, Guía de estudio docente v2) con los precios nuevos.
**Por qué:** revisión pedida por Claudia después del aumento de $10.000. Lo que se cobra y lo que se muestra debe coincidir en todo el recorrido.
**Para la otra IA:** los PDF que se entregan salen de ce_data/ebook/ en el servidor (se suben a mano con el mismo nombre); Drive es solo respaldo. El agente de IA de WhatsApp Business (Meta) se actualiza a mano en la app.

## 2026-11-26 · Precios: 3 textos que quedaron en $40.000 (sitio.pak)
**Qué:** la descripción del inicio («Desde $40.000») y la frase «la cartilla CAR, por nivel desde $40.000» en guias/ebook-gratis y guias/ebook-pruebas-comportamentales pasan a $50.000.
**Por qué:** la publicación del aumento los dejó sin cambiar; en la verificación en vivo se vio que Google mostraría el precio viejo.

## 2026-11-26 · Precios +$10.000 en todos los concursos y niveles (sitio.pak, php.pak, cartilla.enc)
**Qué:** todos los precios de las cartillas suben $10.000. Procuraduría: operativo y administrativo $50.000, técnico $55.000, profesional $60.000, asesor y ejecutivo $65.000. DIAN, CAR y ESE 2: asistencial $50.000, técnico $55.000, profesional $60.000. Docentes: preescolar y primaria $50.000, secundaria y media $55.000, orientador $60.000, directivos $65.000. Paquete DIAN + Procuraduría: de $80.000 a $100.000. Sitio: 1.026 páginas (4.500 precios en texto, 80 en scripts: price() de pagar.html, PX/ESED del inicio, calculadoras). php.pak: chat_core.php (textos y cálculo por nivel) y lib.php (crm_nivel_precio, crm_precio, valor de venta, ambos y fallback). cartilla.enc: plantillas de WhatsApp y correo, NIVP/PRECIO del admin y 3 copias de publicidad; marcador CE-PUB recalculado.
**Por qué:** Claudia decidió subir los precios. El cobro real ya está arriba: el 26-nov a las 12:20 ella cambió en el servidor acceso/wompi.php a `function wp_alza() { return 10000; }` (wp_precio suma wp_alza salvo en «cv»).
**No cambia:** Plan Plus (+$20.000), curso de concejales ($50.000), curso de abogados ($99.000), evaluación de hoja de vida, cifras de ejercicios en las lecciones (UVT, presupuestos) ni los derechos de la CNSC.
**Para la otra IA:** wp_precio_base en wompi.php sigue con los valores viejos y wp_alza suma 10.000; no cambies las dos cosas a la vez o el cobro sube $20.000. El agente de IA de WhatsApp Business (Meta) y los ebooks del Drive se actualizan a mano.

## 2026-11-26 · Noticias: DIAN 2676, las reclamaciones cierran el 27 de noviembre; página de noticias al día; novedades en ESE 2, CORPOMOJANA y Entidades del Orden Nacional (sitio.pak)
**Qué:** (1) noticia nueva /guias/noticia-dian-2676-reclamaciones-cierran-27-noviembre (título «DIAN 2676: las reclamaciones cierran el 27 de noviembre»), con fechas, paso a paso en SIMO, qué revisar antes de enviar y qué sigue; imagen og-…png, NewsArticle y sitemap. (2) /guias/noticias-concursos: «Actualizado el 26 de noviembre», la nota nueva como principal, la del 20 de noviembre pasa a «Últimas noticias», «Para no perderte» suma la nota nueva y la Guía Completa de Procuraduría, y «Lo que publican otros medios» suma 5 notas de esta semana (Procuraduría 27 y 30 nov; ESE 2 27 nov; Entidades del Orden Nacional y CORPOMOJANA 19 y 27 nov; Docentes inscripciones PcD abiertas). (3) Recuadro «Novedad · 26 de noviembre» en /concursos/corpomojana, /concursos/entidades-orden-nacional-2026 (fecha de revisión al 26 nov) y /concursos/ese-2.
**Por qué:** pedido de Claudia («Revisemos noticias»); la página de noticias seguía en el 16-17 de noviembre y mañana vence el plazo de reclamaciones de la DIAN.
**Datos usados:** avisos de la CNSC del 18-20 nov (listas de elegibles 2670-2675 en el BNLE desde el 19 nov; resultados definitivos de pruebas de ejecución y respuestas de ESE 2 el 27 nov), cronograma de la Procuraduría (PDF oficial), El Espectador, Infobae, Emisora Atlántico y Diario del Sur. Sin fuentes de academias.
**Pendiente de verificar:** algunos sitios hablan de 31.211 vacantes docentes tras un ajuste del 19 nov (Malambo y Riohacha); no se cambió la cifra (31.163) hasta confirmarlo en la CNSC.
**Cómo:** /tmp/news26/build.py sobre el sitio.pak de la tanda 2 de SEO (6cc8a30); la noticia es un clon de la del 20 nov con head y cuerpo nuevos. Probado a 390 px sin desborde ni errores.

## 2026-11-26 · SEO tanda 2: el índice de cargos de Procuraduría enlaza las 48 páginas generales (sitio.pak)
**Qué:** /cargos/procuraduria/ suma la sección «Páginas generales por cargo» con enlaces a las 48 páginas generales por código (Citador 6CI-04, Sustanciador 4SU-09, Secretario 5SE-09, Procurador Judicial I y II, etc.), que eran indexables y estaban en el sitemap pero ninguna página del listado las enlazaba.
**Por qué:** Search Console marca 80 fichas de Procuraduría como «Descubierta: actualmente sin indexar»; enlazarlas desde el índice les da un camino de rastreo y fuerza.
**Cómo:** /tmp/seo2/build2.py sobre el sitio.pak de la tanda 1 (1f94aaa); un solo reemplazo exacto en cargos/procuraduria/index.html.
**Qué falta:** el texto de «qué hace un citador / un sustanciador» quedó pendiente: el Manual de Funciones del Drive solo trae extraídas las primeras 80 de 1.205 páginas y esas fichas están en las páginas 1146 a 1197; no se escribe sin la fuente.

## 2026-11-26 · SEO tanda 1: títulos y descripciones de Docentes, noticias cortadas y CORPOMOJANA; cronograma docente al día (sitio.pak)
**Qué:** (1) 6 noticias tenían el título cortado a media frase («…vacantes de», «…el 20 de», «…se», «…ahora», «…y la», «…hasta la»): se reescribieron completos en unos 60 caracteres (title, og:title y twitter:title). (2) /concursos/docentes-fechas: título «Fechas concurso docente 2026: inscripciones y cronograma» y descripción con las fechas (PcD del 23 nov 2026 al 15 ene 2027, general en febrero 2027); en la tabla, Sala Plena «Realizada», acuerdos «21 de octubre de 2026 · Realizada», divulgación «En curso», inscripciones PcD «Abiertas»; «Actualizado el 26 de noviembre». (3) /concursos/doc-guia-concurso: «Concurso docente 2026: etapas, pruebas, pesos y temario». (4) Las 120 páginas de vacantes docentes: título con el número de vacantes («Concurso docente 2026 Municipio/Departamento: N vacantes», y en las de región «…: N vacantes por entidad») y descripción con vacantes, reservadas PcD y empleos; los 120 títulos quedan distintos y en máximo 60 caracteres. (5) /concursos/corpomojana: «Concurso CORPOMOJANA 2026: procesos CNSC 2670 al 2675».
**Por qué:** revisión de Search Console (28 días): fechas docentes 896 impresiones y 22 clics; noticia docente 140 impresiones y 0 clics; vacantes por departamento en posición 5 a 10 sin clics; CORPOMOJANA 129 impresiones y 0 clics; noticias DIAN con título cortado (978 impresiones, 8 clics). El cronograma docente seguía con estados viejos (Sala Plena «Programada», acuerdos «Por realizar»).
**Cómo:** /tmp/seo2/build1.py sobre el sitio.pak publicado (e4a98e3); solo cambia el head de cada página y 4 celdas de la tabla de fechas, con reemplazos exactos verificados.
**Datos usados:** acuerdos de la CNSC del 21 de octubre de 2026 (Acuerdo 309 Tunja, 242 Amazonas en el Drive) y Resolución 11673 de 2026 (inscripciones PcD 23 nov a 15 ene).
**Para la otra IA:** el generador de noticias no debe cortar el título a 60 caracteres a media frase: escribe un título corto completo. Si regeneras las páginas de vacantes docentes, conserva el formato de título y descripción de esta tanda.

## 2026-11-26 · SEO de la Guía Procuraduría: título, subtítulos y enlaces internos (sitio.pak)
**Qué:** (1) /concursos/guia-procuraduria-2026: título para Google «Concurso Procuraduría 2026: guía completa, fechas y pruebas» (el H1 sigue siendo «Guía Completa: Concurso Procuraduría 2026»); subtítulos con lo que se busca: «Lista definitiva de admitidos y fecha del examen», «Cronograma del concurso Procuraduría 2026», «Qué estudiar para la prueba de conocimientos», «Busca tu cargo por número de convocatoria». (2) Enlaces internos a la guía desde /procuraduria (aviso bajo la introducción), Material de estudio y Ejes temáticos (primero en «Sigue estudiando») y la noticia del cronograma (al final).
**Por qué:** pedido de Claudia de revisar el SEO. La guía solo recibía un enlace (desde /concursos/) y su título no empezaba por la búsqueda. Search Console muestra búsquedas de «admitidos procuraduría», «qué debo estudiar» y «NNN-2026 - cargo».
**Cómo:** parche sobre el sitio.pak publicado (c6e69fb), reemplazos exactos verificados (una vez cada uno); probado a 390 px sin desborde.

## 2026-11-26 · Guía Procuraduría: el buscador de cargos muestra y busca el número de convocatoria (sitio.pak)
**Qué:** en /concursos/guia-procuraduria-2026, cada resultado del buscador de cargos muestra su número de convocatoria en verde («Convocatoria 234-2026 · Nivel Técnico»); las páginas generales de un cargo dicen «Página general del cargo» con sus convocatorias (o cuántas son, si pasan de 6). Si se escribe un número («234», «convocatoria 234», «oficinista 241»), busca la convocatoria exacta por su comienzo, sin mezclar 234 con 1234. Se ajustaron la etiqueta y el ejemplo de la barra.
**Por qué:** Claudia buscó «234» y no aparecía el número del cargo: 168 de los 428 cargos no tenían convocatoria en los datos (solo se leía «Convocatoria No.» y no «Conv.») y la búsqueda por número encontraba 234 dentro de 1234.
**Cómo:** la convocatoria propia se toma de la descripción de cada página de cargo y, en las páginas generales, todas las que listan; se quitó index.html. Parche sobre el sitio.pak publicado (8901e5a): solo cambia esa página. Probado: 234, convocatoria 241, 4su-11, oficinista 241 y 1234.

## 2026-11-25 · Procuraduría: página «Guía Completa: Concurso Procuraduría 2026» (sitio.pak)
**Qué:** página nueva /concursos/guia-procuraduria-2026 con 9 secciones e índice: en qué va el concurso (lista definitiva de admitidos 30 nov, fecha de prueba sin publicar, aviso de que no se consulta en SIMO sino en meritoconstruyendoexcelencia.com.co), datos clave (2.826 vacantes, 222.341 admitidos en la lista inicial, 73.559 no admitidos, mínimo 65, 6 niveles, Resoluciones 076, 108 y 133 de 2026, operador Universidad de Antioquia), cronograma, pruebas y pesos por nivel (70/20/10 y 60/20/20, 70 para elegibles, prueba de ejecución), ejes que más se repiten, buscador de los 429 cargos de cargos/procuraduria (nombre, código, dependencia, nivel y convocatoria), precios por nivel ($40.000 a $55.000) con botones al simulacro gratis y a /pagar.html?c=pgn, el mismo buscador de concursos con filtros de /concursos/ y preguntas frecuentes. Datos estructurados Article, BreadcrumbList y FAQPage. En /concursos/ se agregó un aviso «Nuevo» con el enlace, y la página entró al sitemap.
**Por qué:** pedido de Claudia: una guía completa de la Procuraduría dentro de la sección de concursos, con información del concurso y la barra de búsqueda de concursos.
**Cómo:** se partió del sitio.pak publicado (commit d931cb6) usando /concursos/ como plantilla (mismo encabezado, menú y pie); solo se agregó un archivo y se cambiaron concursos/index.html y sitemap.xml con reemplazos exactos verificados. Probada a 1280 y 390 px: sin desborde ni errores de JavaScript, el buscador de cargos encuentra los 3 cargos 4SU-09 y el de concursos filtra. Se reconstruyó sitio.pak firmado (CS1).
**Datos usados:** fechas verificadas el 25 nov con El Tiempo y Más Colombia y la plataforma oficial; pesos y resoluciones de las guías ya publicadas. Sin fuentes de academias de la competencia.
**Qué falta:** el 30 nov, o cuando salga la fecha de la prueba escrita, actualizar la sección 1, el cronograma y la fecha de «Actualizada». 
**Para la otra IA:** la página se genera con /tmp/gp/build.py (los cargos vienen de cargos/procuraduria/*.html). Si regeneras los cargos de Procuraduría, regenera también la lista del buscador de esta página.

## 2026-11-24 · Publicidad: mes completo, 4 publicaciones diarias (cartilla.enc)
**Qué:** la sección Publicidad del admin tiene ahora 120 publicaciones del 24 de noviembre al 23 de diciembre de 2026, 4 por día, una de cada concurso: Procuraduría, CAR, ESE 2 y Docentes (horas 7:00 a. m., 11:30 a. m., 3:30 p. m. y 7:30 p. m., rotando el orden cada día). Cinco semanas: 23-29 nov (24), 30 nov-6 dic (28), 7-13 dic (28), 14-20 dic (28), 21-27 dic (12, hasta el 23). Cada una trae imagen de feed (1080x1350) y de historia (720x1280), copys de página, grupos, WhatsApp, historia y estado, respuesta a comentarios, nota, objetivo y fuentes. Se borraron las semanas antiguas (26 oct a 22 nov, 69 publicaciones), como pidió Claudia. DIAN ya no lleva piezas.
**Diseño:** Procuraduría y Docentes con el estilo azul de siempre; CAR con fondo blanco y gris difuminado, verde en textos y "Corporaciones Autónomas Regionales" bajo la palabra CAR (aprobado por Claudia); ESE 2 con el mismo estilo en turquesa y azul y "Empresas Sociales del Estado". Mezcla de noticia, contenido útil (normas y funciones), retos con respuesta a las 9:00 p. m., encuestas, confianza y venta.
**Por qué:** Claudia pidió 4 publicaciones diarias durante un mes para Procuraduría, CAR, ESE 2 y Docentes, según el calendario actual y lo que se vende.
**Cómo:** parche sobre el cartilla.enc publicado: se descifró, se reemplazó solo el JSON de pub-data (el resto del archivo queda idéntico y el marcador CE-PUB no cambia) y se volvió a cifrar; ida y vuelta verificada. Las imágenes van más livianas (unos 225 KB por publicación) y el archivo baja de 92,6 a 86,7 MB.
**Datos usados:** Procuraduría: lista definitiva 30 nov (plataforma oficial), conocimientos eliminatoria mínimo 65, pesos 70/20/10 y 60/20/20, 70 % para lista de elegibles. CAR: 1.832 vacantes en 33 corporaciones (Más Colombia), aplazamiento hasta el 31 dic (CNSC vía Corponor), sueldos de Corpocesar de $1,7 a $7,9 millones (Radio Guatapurí, 19 nov). ESE 2: 3.044 vacantes en 98 ESE, inscripciones cerradas el 31 jul, verificación de requisitos sin fecha. Docentes: inscripción con reserva para personas con discapacidad del 23 nov 2026 al 15 ene 2027 en SIMO (Res. 11673 de 2026). Sin fuentes de academias de la competencia. ESE 2 no tiene simulacro gratis publicado: sus piezas ofrecen ver gratis los ejes del cargo.
**Qué falta:** verificar la fuente oficial el día anterior a cada pieza de noticia (30 nov Procuraduría; recordatorios de Docentes 10 y 22 dic; CAR 22 dic; ESE 2 22 dic). Si la CNSC fija fecha de inscripciones CAR o de verificación de ESE 2, o la plataforma de la Procuraduría la fecha de pruebas, cambiar las piezas afectadas.
**Para la otra IA:** pub-data se armó con /tmp/mes (data.py con los textos, build.py con las imágenes). No vuelvas a agregar las semanas antiguas.

## 2026-11-20 · Procuraduría: página de ejes temáticos por nivel (sitio.pak)
**Qué:** página nueva /guias/ejes-tematicos-concurso-procuraduria-2026 con los ejes de la cartilla de cada nivel (profesional, asesor, ejecutivo, técnico, administrativo, operativo): cuáles están en todos los cargos, cuáles cambian según el empleo y cuántas lecciones tiene cada uno, más el peso de las pruebas (Resolución 108 de 2026) y enlaces a /procuraduria y al simulacro. Solo nombres de ejes y número de lecciones, tomados de las páginas de cargos que ya eran públicas; el contenido sigue siendo de pago. Se agregó al sitemap y se enlazó desde la guía «Material de estudio Procuraduría 2026».
**Por qué:** en Search Console la gente busca «ejes temáticos concurso procuraduría 2026» (posición 5,6) y «qué debo estudiar», y no teníamos una página que respondiera eso. Procuraduría casi no recibe clics frente a DIAN.
**Para la otra IA:** la página se generó a partir de cargos/procuraduria/*.html; si cambian los ejes de los cargos hay que regenerarla. Fuentes: solo oficiales y medios.

## 2026-11-20 · Precios sin alza: wompi.php (solo servidor, cambio manual)
**Qué:** en acceso/wompi.php (archivo que vive solo en el servidor, no está en php.pak) la función `wp_alza()` quedó como `function wp_alza() { return 0; }`. Antes devolvía 10000 desde el 21-nov-2026 00:00 (epoch 1795237200). El comentario de arriba sigue describiendo el alza vieja; ignóralo.
**Por qué:** Claudia decidió no subir precios por ahora. Sin este cambio el cobro subía $10.000 a la medianoche.
**Para la otra IA:** no vuelvas a poner la alza ni el epoch. Cuando se decida subir, se cambia esa misma línea en el servidor. No hay otra copia de la fecha en el sitio ni en php.pak.

## 2026-11-20 · SEO: títulos, descripciones y sitemap (sitio.pak)
**Qué:** auditoría de las 1.355 páginas (1.030 indexables, 325 con noindex a propósito: 310 cargos DIAN que redirigen a /dian, pago, 404 y similares). Estaba bien: todas con título, canonical, un solo H1, datos estructurados y sin títulos repetidos entre indexables. Se corrigió: (1) 78 títulos demasiado largos (noticias de 104-122 caracteres, vacantes y empleos de Docentes, Procuraduría) recortados a unos 60 sin perder el sentido; (2) 7 descripciones de más de 160 caracteres recortadas (también en og:description); (3) inicio: título y descripción ahora nombran ESE 2; (4) sitemap: 3 páginas de cargos de Procuraduría que faltaban (asesor 1AS-21, jefe de división 2JD-22, auxiliar administrativo 5AM-09).
**Por qué:** Google corta los títulos de más de ~60 caracteres y muestra «...» en vez de lo importante; ESE 2 ya está en venta y no aparecía en lo que Google muestra del inicio; el sitemap debe listar todo lo indexable.
**Para la otra IA:** los generadores (mkcargos_*, noticias) deben producir títulos de máximo ~60 caracteres y descripciones de máximo 160, o este arreglo se pierde al regenerar. Sin «| Concursos del Estado» en las noticias. 14 páginas de Procuraduría con título largo quedaron igual porque el recorte las dejaba repetidas: distínguelas por OPEC en el generador.

## 2026-11-20 · Admin: «Pagos sin terminar» (cartilla.enc, php.pak)
**Qué:** nueva pantalla en Ventas con las personas que empezaron un pago en Wompi en los últimos 21 días y no lo completaron (pendiente, rechazado, con error o anulado), sin quien ya compró después ni los clientes con código. Cada fila trae botón de WhatsApp con el mensaje ya escrito y «Copiar mensaje». También aparece en Alertas. Servidor: operación nueva `crm_sin_pagar` en acceso/lib.php (solo administradora, solo lectura sobre wompi_pedidos.json).
**Por qué:** hay muchas más visitas al pago que ventas; recuperar a quien casi paga es lo más rápido para vender más. No cambia precios ni lo que ve el cliente.
**Para la otra IA:** la cartilla se rehízo sobre la versión publicada (con ESE/CAR/Docentes por nivel); no regreses a una copia anterior.

## 2026-11-20 · Reporte de solo lectura para Claude (acceso/reporte.php, php.pak)
**Qué:** archivo nuevo acceso/reporte.php. Con una clave larga en el enlace devuelve, en JSON, solo cifras agregadas: ventas e ingresos (hoy, 7, 30 y 90 días, total), ventas por concurso, fuente y campaña, contactos por etapa, nuevos, pagos por validar, seguimientos vencidos y de hoy, motivos de pérdida, conteo de códigos (activos, por vencer, vencidos) y las visitas del sitio. No devuelve nombres, correos ni teléfonos. En el servidor solo se guarda el hash SHA-256 de la clave (constante REPORTE_HASH); la clave la tiene Claudia. Intentos fallidos usan el límite de intentos del admin y responden 404.
**Por qué:** Claudia pidió que Claude pueda consultar las ventas del admin sin abrir el navegador ni saltarse la verificación por correo con datos personales. Para revocar el acceso se cambia REPORTE_HASH o se borra el archivo y se publica de nuevo. No cambia nada para clientes ni para el admin.
**Para la otra IA:** al regenerar php.pak conserva acceso/reporte.php.

## 2026-11-19 · CAR en venta directa en el inicio
**Qué:** en el buscador de cargo del inicio, los resultados de CAR ya no dicen «Avísame» ni «avisen cuando esté la cartilla»: muestran «Pedir acceso» con el mensaje «Quiero el acceso», igual que los demás concursos (el botón «Pagar en línea» ya existía).
**Por qué:** pedido de Ariel: CAR sale a la venta; la cartilla CAR ya está disponible por los tres niveles.

## 2026-11-19 · ESE 2 sale a la venta (nivel asistencial)
**Qué:** (1) Página /concursos/ese-2 reemplaza la de «cartilla en preparación»: buscador por OPEC, cargo o ESE sobre las 475 ofertas asistenciales, datos del proceso, precio $40.000 y enlaces a pagar. (2) pagar.html: ESE 2 como concurso (solo nivel Asistencial, $40.000) con buscador de cargo (OPEC). (3) Inicio: sección ESE 2 y ESE en el buscador de cargo y en el menú de 906 páginas (menú, selector de concurso y pie). (4) Listado /concursos/: tarjeta ESE 2 pasa a «Cartilla disponible: nivel asistencial». (5) og-ese.png y sitemap. (6) Servidor: Rocky y el bot de WhatsApp aceptan 'ese' en IRPAGAR y PAGO y conocen la cartilla y su precio; los códigos ESE empiezan por S.
**Por qué:** pedido de Ariel: poner ESE en venta. Solo asistencial porque técnico y profesional no tienen contenido todavía (el servidor de pagos rechaza esos niveles para ese).
**Para la otra IA:** wompi.php NO está en el repositorio (se sube a mano a acceso/). Se entregó a Ariel una versión con ESE: wp_precio ese->40000 solo asistencial (ese-asi), prefijo de código S y nombre «ESE 2». Cuando se suba el aumento de $10.000 del 21 de nov hay que subir también ESE (wp_precio en wompi.php, price() y CG en pagar.html, PX en index.html, crm_precio en lib.php, chat_core.php y el texto de la página ese-2). Técnico y profesional: al abrirlos, agregar sus ofertas a ESED/CG, a OPT de pagar.html y a wp_precio.

## 2026-11-19 · ESE solo para quien paga
**Qué:** si el plan de una cuenta está vacío o no se reconoce, el servidor ya no le entrega el módulo ni los datos de la cartilla ESE. ESE se abre solo con un plan que lo incluya (ese-asi, ese-tec, ese-pro, ese-todos) o a la administradora. Las cuentas gratis y el curso de abogados ya no recibían nada de pago.
**Por qué:** pedido de Ariel: que ESE solo lo vea quien paga. Los planes no reconocidos conservan lo que ya tenían de DIAN, Procuraduría, CAR y Docentes para no dejar sin acceso a clientes antiguos.

## 2026-11-19 · Cartilla ESE 2: contenido solo de salud y ficha por áreas
**Qué:** (1) Se quitó de los capítulos genéricos de la cartilla ESE todo lo exclusivo de otros concursos: casos y preguntas de ambiente (CAR), docentes, planeación nacional, cobro coactivo tributario y referencias a DIAN y corporaciones autónomas, además del video del derecho de petición y restos de código heredado. (2) «Mi cargo» muestra la ficha del manual de funciones dividida como el manual: identificación, propósito, funciones generales, funciones específicas por área (con los capítulos de estudio de cada área) y requisitos. Solo se reemplazaron los módulos s-ese y d-ese; el resto de la cartilla se mantiene como estaba.
**Por qué:** pedido de Ariel: ningún contenido exclusivo de otro concurso en el curso ESE y fichas organizadas por tema como en el manual real.

## 2026-11-19 · Admin: número rojo de alertas urgentes en el menú Hoy
- Qué: el menú Hoy muestra un número rojo con las alertas urgentes (pagos por validar, seguimientos vencidos y códigos vencidos que siguen activos), el mismo criterio de la sección «Urgente» de Alertas.
- Por qué: ver desde cualquier pantalla si hay algo que no puede esperar. Usa los mismos datos que ya cargaba el menú para el número de Ventas; no hace consultas nuevas.

## 2026-11-19 · Coherencia del panel de administración
**Qué:** (1) «Estadísticas» pasa del grupo Sistema al grupo Ventas, junto al Embudo, porque es análisis de ventas y visitas. (2) Una sola palabra para la persona que aún no compra: «contacto» (antes se mezclaban lead y prospecto) en Estadísticas, Rendimiento, Pegar datos y Base de datos; «Lead» queda solo como nombre del evento de Meta. (3) El número rojo de Ventas usa la misma regla que la pantalla Seguimientos (sin en frío, perdidos ni clientes). (4) El título de la pantalla es «Estadísticas», igual que el menú.
**Por qué:** pedido de Claudia de revisar la coherencia de todo el panel: el mismo concepto tenía tres nombres, una pantalla estaba en un grupo que no le correspondía y dos números rojos contaban distinto lo mismo. No cambia datos ni accesos.

## 2026-11-19 · Estadísticas reordenadas y gráficos mejorados
**Qué:** el panel se organiza en 5 secciones numeradas (Panorama, Tráfico, De dónde llegan y qué leen, Interés que se vuelve contacto, Contactos y ventas). Panorama con 6 cifras comparadas con los 7 días previos (flecha y minigráfico). Visitas por día con eje, promedio móvil de 7 días, fines de semana en gris, hoy resaltado y pico anotado. Mapas de calor día×hora para visitas y para contactos. Origen en barra apilada al 100 % y tasa de conversión a WhatsApp por origen con aviso de muestra pequeña. «Visitante o cliente» en barra apilada.
**Por qué:** pedido de Claudia: ordenar el panel y aplicar normas de análisis de datos (comparar, mostrar proporciones, tasas en lugar de solo volumen, ejes y escala visibles, un solo color con énfasis). Solo cambia la pantalla Estadísticas; no toca datos ni accesos.

## 2026-11-19 · Estadísticas: mapa de calor de visitas por día y hora
- Qué: el servidor ahora entrega también la matriz día de la semana por hora (acceso/lib.php, ce_visitas_resumen), calculada con las horas que ya se guardaban por día; Estadísticas muestra el mapa de calor «Día y hora» con el momento más activo.
- Por qué: saber cuándo publicar y responder. No guarda datos nuevos ni cambia nada para el visitante; ya trae los últimos 30 días.

## 2026-11-19 · Campaña de origen en cada contacto y ventas por campaña
- Qué: el contacto del Embudo tiene un campo nuevo «Campaña de origen» (con sugerencias de las ya usadas) y el servidor lo guarda (acceso/lib.php, función crm_campos, una línea). En Rendimiento de marketing hay una tabla «Ventas por campaña» con contactos, ventas, ingresos y costo por venta cuando el nombre coincide con el de la campaña en Meta.
- Por qué: hasta ahora el costo por venta era global; con la campaña anotada se ve cuál campaña vende y cuánto cuesta cada venta. No cambia nada de lo que ve el cliente; los contactos sin campaña quedan igual.

## 2026-11-19 · Admin: pantallas Seguimientos y Alertas (grupo Hoy)
- Qué: "Seguimientos" lista los contactos que necesitan un mensaje (a punto de pagar, seguimiento vencido, para hoy, sin movimiento, en frío) con botón de WhatsApp y acceso al embudo; "Alertas" reúne lo urgente (pagos por validar, seguimientos vencidos, códigos vencidos), lo que hay que atender (por vencer, pagaron y no ingresan, sin movimiento, por revisar) y lo informativo (clientes estancados o sin empezar), cada una con su botón para ir a resolverla.
- Por qué: en Hoy solo se veían los primeros 6 seguimientos y las alertas estaban repartidas en varias pantallas. Solo lee datos que ya existen; no modifica nada.

## 2026-11-19 · Admin: Códigos más ordenado (pestañas, menú por fila, tarjetas en celular)
- Qué: pestañas arriba de la tabla (Todos, Activos, Por vencer, Sin ingresar, Sin nivel, Desactivados) con su conteo; cada fila muestra WhatsApp (o correo) y Administrar, y el resto (correo, copiar para WhatsApp, mensaje de renovación) queda en "Más acciones"; las acciones generales (sesiones de admin, datos de una persona, respaldo, fecha de fin de acceso, asignar niveles) pasan a un menú "Más acciones"; en celular cada código se ve como una tarjeta con sus títulos.
- Por qué: la tabla tenía hasta cinco botones apilados por fila y filtros sueltos, y en celular obligaba a deslizar. Se conservan los campos editables (correo, celular, vence, pagó, plan, medio de pago) y todas las acciones con la misma función; solo cambia dónde están. No se hizo la ficha lateral.

## 2026-11-18 · Admin: versión celular de Rendimiento y Estadísticas
- Qué: en pantallas pequeñas las cajas de Rendimiento van en una sola columna (antes una quedaba como tira vertical); el botón Cerrar no se parte; las tarjetas de cifras van de a dos por fila con números que se ajustan; se quitaron anchos mínimos que obligaban a deslizar tablas y el embudo; las tablas de comparación por origen se reacomodan; el menú inferior ya no parte "Comunicación".
- Por qué: en el celular se veía desordenado y con columnas aplastadas. En computador no cambia nada.

## 2026-11-18 · Admin: gráficas más claras en Rendimiento y Estadísticas
- Qué: las listas planas pasan a barras con etiqueta completa, porcentaje del total y la mayor resaltada; la hora pasa a columnas con eje, promedio y pico; el origen de visitas a una barra al 100 %; nuevas tablas "qué origen lleva más a WhatsApp / suscribe más" con tasa (clics entre visitantes del mismo origen); los ID numéricos de campaña de Meta se muestran como "Anuncio Meta …".
- Por qué: el volumen solo no dice qué origen es mejor; la tasa sí. Y los gráficos planos con texto cortado dificultaban leer. No cambia datos ni otras pantallas.

## 2026-11-18 · Admin: barra superior más compacta
- Qué: título más pequeño, se quita la palabra "ADMINISTRACIÓN" y el nombre de usuario en pantallas menores de 1600 px, y se reducen los espacios de los botones del menú.
- Por qué: que todo quepa en la barra sin barras de desplazamiento. Solo cambia la apariencia.

## 2026-11-18 · Admin: dona de estado de leads en Estadísticas
- Qué: nueva gráfica de dona (activos, en proceso, fríos, perdidos) en Estadísticas.
- Por qué: ver de un vistazo cómo está la base de clientes. Solo se agrega una caja; no cambia datos ni otras gráficas. El mapa de calor de leads por día y hora ya existía.

## 2026-11-18 · Admin: pantalla "Rendimiento de marketing"
- Qué: nueva pantalla en Comunicación con inversión Meta, conversaciones, costo por conversación y por venta, campañas, contenido que suscribe y lleva a WhatsApp, guías más leídas, origen de clics y mejor hora, y recomendaciones de la semana.
- Por qué: para decidir contenido y publicidad (Facebook, Instagram, WhatsApp) con datos reales que ya se guardan. No cambia ningún dato ni otra pantalla.


## 2026-11-03 06:47 - cartilla.enc
Corrige las explicaciones de 6 preguntas de ofimática (Excel, Word y Outlook) en las cartillas DIAN y Procuraduría: #¡DIV/0!, CONTARA, Ctrl+N, F7, Ctrl+1 y confirmación de lectura. Las respuestas correctas no cambian; ahora cada explicación habla de la respuesta correcta.

## 2026-11-03 06:48 - cartilla.enc
Corrige la publicacion anterior: la reconstruccion habia dejado fuera la funcion de indicadores de la cartilla (REF_API). Se restaura la version completa (control: 309 cargos con listado y temas enlazados) y se aplican solo las correcciones de 6 explicaciones de ofimatica (#¡DIV/0!, CONTARA, Ctrl+N, F7, Ctrl+1 y confirmacion de lectura en Outlook) en DIAN y Procuraduria.

## 2026-11-03 07:35 - cartilla.enc
Se retrocede la cartilla a la version del 31 de octubre (commit a408e22), por solicitud de Claudia, mientras se revisan los reportes de ingreso de esta manana. Se deshacen las dos publicaciones de hoy (ef0ac33 y 32d7386): correcciones de explicaciones de ofimatica (DIAN y Procuraduria). El historial no se reescribe: es un commit nuevo que restaura el archivo.

## 2026-11-03 08:02 - cartilla.enc
Parche sobre la version publicada del 31 de octubre (con panel admin y los 4 concursos): el error de BUSCARV pasa de #N/A a #N/D en 13 sitios de DIAN y Procuraduria (el nombre en Excel en español); tabla de atajos aclara que Ctrl+E es Seleccionar todo solo en Word y en Excel es Relleno rapido; explicaciones corregidas del riesgo de deteccion, la carrera especifica de la DIAN (Decreto Ley 927 de 2023) y el FURAG; la regla de formato condicional ya no pinta filas vencidas. Freno de seguridad verificado: no pierde contenido.

## 2026-11-03 21:50 - cartilla.enc
Cuadernillos de DIAN y Procuraduria: al terminar, ademas de "Para repasar" (solo las falladas), ahora hay un desplegable "Revisar todo el cuadernillo (N preguntas, con tu respuesta y la correcta)". Muestra todas las preguntas: en las de conocimientos, las opciones con la correcta en verde (check) y tu respuesta errada en rojo, mas la explicacion; en las comportamentales e integridad (DIAN), tu respuesta y la alineada con el perfil. Marca cada una como acertaste, por repasar o sin responder. Pedido por una clienta que no podia repasar el cuadernillo completo. Solo se agrega codigo en endExam (DIAN) y endQ (Procuraduria): el resto de la cartilla queda identico a la version del 3 de noviembre 08:02 (control: mismas 4.150 preguntas, ida y vuelta de cifrado verificada).


## 3 nov 2026, 23:05 — Simulacro gratis DIAN 2676: de 30 a 50 preguntas
- El simulacro gratis de la DIAN (cuenta gratuita) pasa de 30 a 50 preguntas, cada una con su razón. Se añaden 20 nuevas: Aduanero 3, Analítica 4, Fiscalización 4, Comunicaciones/gestión 4, La DIAN e integridad 3, Cartera 2. Quedan 50 repartidas en las 6 áreas y el resultado por área suma sobre 50.
- Se actualizan los textos de esa página (título, descripción, "Unos 45 minutos") y el catálogo gratis del panel (lib.php) a "50 preguntas".
- Los demás concursos y los mensajes de ventas (que dicen 30) no cambian.
- Para volver atrás: revertir este commit (restaura cartilla.enc y php.pak anteriores).

## 3 nov 2026, 23:50 — SEO: títulos de cargos más cortos y sitemap
- 405 páginas de cargos (DIAN y Procuraduría) tenían títulos de 64 a 136 caracteres que Google corta. Ahora llevan "Cargo · Dependencia · Concurso" en unos 60 a 66 caracteres, sin la palabra "Cartilla" al inicio y sin puntos suspensivos. Los títulos siguen siendo únicos (se mantiene el sufijo (2), (3) donde dos empleos coinciden). El H1 y el contenido no cambian.
- Se agrega al sitemap la página concursos/examen-estado-abogados, que estaba fuera.
- Para volver atrás: revertir este commit.

## 4 nov 2026, 07:40 — SEO: corrección de títulos de cargos
- El cambio de ayer (79ca5e1) recortaba tanto algunos títulos que varios cargos 3PU-17 quedaban casi iguales ("Preventivo · Procuraduría (2)…(6)"). Ahora los cargos que chocaban al acortarse usan una versión un poco más larga que conserva lo que los distingue (hasta 97 caracteres solo en esos casos); los demás siguen en unos 60.
- Resultado: 410 títulos de cargos revisados, ninguno repetido en todo el sitio, solo 16 con sufijo (n). Solo cambia la etiqueta <title>; el contenido de las páginas no cambia.
- Sitemap: se mantiene examen-estado-abogados.

## 4 nov 2026, 10:15 — Celular: menú y búsqueda por concurso en todo el sitio
- Antes, en pantallas de celular se ocultaban todos los enlaces de navegación y el encabezado ocupaba dos filas. Ahora es una sola fila: logo, "Cuenta gratis", "Mi cartilla" y un botón de menú (☰).
- El menú abre un panel con: búsqueda de cargo con selector de concurso (DIAN, Procuraduría, CAR, Docentes), enlaces a cada concurso, Inicio, Cómo funciona, Precio, Guías, Preguntas, Suscríbete, WhatsApp y modo claro/oscuro.
- En las páginas de cargos, guías y concursos aparece una barra "Buscar mi cargo por concurso" bajo el encabezado, que abre el menú con la búsqueda. La búsqueda lleva a la portada con el cargo y el concurso ya cargados (/?q=...&c=...).
- El botón flotante de WhatsApp pasa a ser un círculo para no tapar el texto, y se oculta cuando ya está la barra "Pedir mi cartilla por WhatsApp". El botón de compartir sube para no pisarla.
- Escritorio sin cambios. Se aplica a las 749 páginas con encabezado. Para volver atrás: revertir este commit.

## 4 nov 2026, 10:55 — Celular: ajuste para pantallas de 320 px
- En celulares muy angostos (320 px) el encabezado nuevo se salía 10 px a la derecha y aparecía desplazamiento horizontal. Se reducen relleno, tamaño de letra y logo en pantallas de hasta 360 px. Sin cambios en pantallas mayores ni en escritorio.

## 2026-11-04 11:50 — Simulacros gratis: pregunta final en 61 enunciados
- Procuraduría (10–30), CAR (11–30) y Docentes (11–30): los casos terminaban sin la pregunta (reporte de un cliente, p. ej. Procuraduría 28). Se agregó la pregunta "¿…?" a cada uno; opciones, respuestas y explicaciones no cambian.
- Solo cartilla.enc (los simulacros gratis viajan dentro de la cartilla).

## 2026-11-04 14:05 — Revisión de preguntas: explicaciones y enunciados
- Auditadas 4.978 preguntas (cartillas DIAN, Procuraduría, CAR, Docentes y simulacros gratis).
- 1.061 explicaciones que eran solo una cita ("Art. 67 CPACA.") o una palabra ahora dicen cuál es la respuesta correcta y por qué, conservando la cita como "Fundamento".
- 5 preguntas de Procuraduría tenían invertidos el caso y la pregunta ("Según el art. 41" / "¿Cuándo se perfecciona...?"): corregidas, con la norma completa.
- 1 pregunta DIAN sin pregunta final: corregida.
- Las copias comprimidas (br-dian, br-pgn) que recibe casi todo navegador estaban desactualizadas frente al texto fuente: regeneradas, así que también llegan las correcciones anteriores.
- Pendiente: ~1.470 preguntas donde la opción correcta es bastante más larga que las otras (se adivina por longitud).

## 2026-11-04 16:55 — Cartilla más rápida
- Los datos de CAR y Docentes (6,2 MB) salieron del bloque principal a `<script id="d-car">` y `<script id="d-doc">` (+ copias br-dcar, br-ddoc).
- acceso/index.php (php.pak): a quien no tiene CAR/Docentes ya no se le envían; a quien sí, van como archivo aparte cacheado (`/acceso/?js=dcar|ddoc`).
- Marcador CE-PUB corregido (estaba desfasado desde el cambio del simulacro de 50): el servidor vuelve a leer solo la parte necesaria del archivo en vez de los 40 MB completos.
- Página de un alumno DIAN/Procuraduría: de ~1,6 MB comprimidos a ~0,2 MB.

## 2026-11-04 18:10 — Cuadernillo: revisión pregunta por pregunta
- Resultado del cuadernillo (DIAN y Procuraduría): nuevo recuadro "Revisa pregunta por pregunta" con Anterior/Siguiente y filtro (todas, falladas y sin responder, acertadas). Muestra el caso, el enunciado, las opciones con ✓ correcta y ✗ tu respuesta, y la explicación.
- Antes la revisión completa estaba escondida al final en un desplegable; la lista "Para repasar" quedó como resumen plegable debajo.

## 2026-11-04 19:20 — Revisión completa en todos los resultados
- Nuevo revisor común (window.__ceRVH / __ceRI / __ceRV): cada pregunta muestra caso, enunciado, todas las opciones con ✓ correcta y ✗ tu respuesta, "Sin responder" si aplica y "Por qué" con la explicación; navegación una por una y filtro Todas / Falladas y sin responder / Acertadas.
- Aplicado en: práctica y examen de DIAN, Procuraduría, CAR y Docentes; cuadernillos DIAN y Procuraduría (se quitó la lista resumida); cuestionarios de capítulos y lecciones (motor QUIZ); simulacros gratis DIAN 50, Procuraduría, CAR y Docentes; cuestionario del capítulo gratis de derecho de petición; curso de abogados.

## 2026-11-04 20:30 — Verificación de respuestas DIAN con cifras y plazos
- Revisadas 794 preguntas DIAN (cartilla + simulacro gratis de 50) con plazos, cifras, porcentajes, UVT y sanciones; las dudosas se verificaron en fuente (art. 260-11, art. 640, art. 804 ET; Ley 2586 de 2026).
- Corregidas 2 claves equivocadas sobre imputación del pago (art. 804 ET, imputación proporcional desde la Ley 1819 de 2016): pregunta del banco DIAN (clave pasa a "en proporción") y pregunta 1 del simulacro gratis de 50 (reescrita con cifras limpias).
- Nota agregada a la pregunta de interés moratorio "según la Ley 1066": hoy es usura de consumo menos dos puntos.
- 7 explicaciones con comas sobrantes ("25 %,.").

## 2026-11-04 21:40 — Verificación DIAN contra los 11 documentos oficiales
- Se cotejaron 308 preguntas DIAN con los documentos fuente: Ley 2586 de 2026, Acuerdo 21 de 2025 (DIAN 2676), Resolución 0065 de 2024 (diccionario de competencias), PGD v3, cartilla CT-CAC-0054, Código de Integridad CG-TAH-0002, PTEP 2025-2026 v3, PR-CAC-0494, Resolución 000017 de 2018, Manual de Contratación MN-FI-0013 y PEI 2024-2026. Ninguna clave errada.
- Ley 2586, caso del serial mal digitado: la explicación ahora cita la corrección sin sanción en 30 días hábiles (art. 15, num. 15.2.2.4), la multa del 15 % / 30 % FOB (art. 17, num. 4) y que la aprehensión solo procede si no se paga (art. 26, num. 2).
- PGD, metadatos del firmante: se cambia un distractor que mencionaba "el tamaño del archivo", que sí es metadato mínimo y podía confundir.

## 2026-11-04 20:30 (Bogotá) — DIAN: revisión de las 1.237 preguntas restantes (sin cifras)
- Se revisaron una por una las preguntas DIAN que no tenían cifras ni citaban los 11 documentos (procedimiento tributario, CPACA, archivo, control interno, contratación, cambiario, aduanero, LA/FT, analítica, ofimática, razonamiento). Ninguna otra clave errada.
- Imputación del pago (caso del contribuyente que paga 10 millones): decía "sanciones, intereses e impuesto" (regla anterior a 2016). Ahora la clave es la imputación proporcional del art. 804 E.T. (Ley 1819 de 2016) y el caso se ajusta. En otra pregunta, "reimputa en el orden legal" pasa a "en la proporción legal".
- Plan Anticorrupción: 3 preguntas (DIAN, Procuraduría y la versión de práctica) daban como respuesta el Plan Anticorrupción y de Atención al Ciudadano. Desde la Ley 2195 de 2022 y el Decreto 1122 de 2024 es el Programa de Transparencia y Ética Pública con su plan anual; se actualizan clave y explicación. También se actualizan la lección de la Ley 1474 (art. 73) y la entrada del glosario.
- Estructura DIAN: la explicación de las siete subdirecciones de la Dirección de Gestión de Impuestos ahora las nombra completas (Decreto 1742 de 2020, art. 5).

## 4 nov 2026 — Procuraduría: revisión de las 1.038 preguntas
- Se revisaron las 1.038 preguntas de Procuraduría contra el Código General Disciplinario (Ley 1952 de 2019 con la Ley 2094 de 2021), el CPACA, la Ley 2220, las leyes 80/1150, 594, 1448, 1581 y 1010 y la Constitución. Todas se ven con pregunta, opciones, respuesta correcta y explicación en cuadernillos, simulacros y quices.
- Corregida una clave errónea (cooptación de la política: la respuesta correcta era la primera opción).
- Prescripción y caducidad: la explicación de la prescripción ahora cita el art. 33 (cinco años desde la consumación, se interrumpe con la notificación del fallo de primera instancia) y aclara que la caducidad figura en el art. 32 pero la ley no le fija término. La pregunta que confundía caducidad con "no iniciar a tiempo" pasa a preguntar qué interrumpe la prescripción.
- Falta grave culposa: sanción corregida a suspensión de uno a doce meses (art. 48, num. 4).
- Gobierno Digital: se reemplazan los "dos componentes" (TIC para el Estado y para la Sociedad) por los cinco elementos del Decreto 767 de 2022.
- Se retira el número de artículo no verificado del Decreto Ley 263 de 2000 y se aclara la atribución del rango de humedad del papel (no es el del Acuerdo 049 de 2000 del AGN, derogado).

## 4 nov 2026 (noche) — Procuraduría: cotejo con el Plan de Conservación, PINAR y políticas
- Se cotejaron las preguntas de gestión documental con el Plan de Conservación Documental (DO-PL-02) y el PINAR (DO-PL-01): ocho programas (el de saneamiento ambiental es el tercero), SIC = Plan de Conservación + Plan de Preservación Digital, proyectos 4 (SIC), 6 (SGDEA) y 12 (Biblioteca) y el objetivo de ponderar aspectos críticos, todos coinciden.
- La explicación de la humedad del papel se ajusta al plan: 40 % a 50 % de humedad relativa, entre 15 y 20 °C y 100 lux o menos, rangos que el plan atribuye al Archivo General de la Nación.

## 4 nov 2026 (noche) — Procuraduría: cotejo con las Resoluciones 130 de 2024 y 435 de 2022
- Resolución 130 de 2024 (instrumentos archivísticos): coinciden las preguntas sobre qué adopta el art. 1 (política, PINAR, PGD y SIC), que la Tabla de Control de Acceso sigue vigente por el art. 2, y las definiciones de PGD, PINAR y SIC.
- Resolución 435 de 2022 (acoso laboral y Comités de Convivencia): coinciden las preguntas de integración (dos y dos con suplentes), sesiones trimestrales con cinco días de antelación, desistimiento tácito al mes, inasistencia del denunciado y buzón violeta.
- Una pregunta cambia: el acoso sexual no va "a la Procuraduría" sino al buzón violeta para activar el protocolo, con cita de los arts. 22 y siguientes.

## 5 nov 2026 — DIAN: OPEC 236911 (Inspector II, ficha TP-DE-3003)
- Se carga el listado oficial de indicadores del empleo 236911 (Inspector II, nivel Profesional, todos los procesos, ficha transversal TP-DE-3003): 11 funcionales y 15 comportamentales y de valores, tomados de la consulta de indicadores del proceso DIAN 2676. Ahora la OPEC aparece en el mapa del cargo y en el listado oficial, y cada indicador lleva a la lección donde se estudia.
- Cobertura: los 26 indicadores quedan enlazados a una lección existente (MIPG, control interno y auditoría, estructura y misionalidad, razonamiento analítico, competencias y valores). Se agrega al capítulo del cargo la lección "Gestión del riesgo e indicadores" (del proceso de planeación) para el indicador de gestión.
- Pendiente: la estrategia de rendición de cuentas se estudia hoy en la lección de PQRSF (Ley 1757 de 2015); falta una lección propia con el texto de la norma.

## 2026-11-05 10:32 - cartilla.enc
Nueva leccion "Rendicion de cuentas: Ley 1757 de 2015 y la estrategia 2026 de la DIAN" en Gestion publica y en el capitulo transversal del Inspector II (OPEC 236911), con la Ley 1757 arts. 48 a 56, los elementos y etapas del Manual Unico y el caso DIAN (autodiagnostico 2025, Comites TAC). Incluye 10 preguntas con explicacion y 3 fichas; el indicador "Estrategia de rendicion de cuentas" ahora enlaza a esa leccion.

## 2026-11-05 10:49 - cartilla.enc
Procuraduria, "Mi convocatoria": las funciones de los cargos que hablan de ciudadania, canales de atencion y lenguaje claro enlazan a Atencion al usuario; conservacion y expedientes a Gestion documental; viaticos, caja menor y gasto a Presupuesto; rendicion de cuentas y audiencias publicas a Gestion publica; desaparicion forzada y violencia contra la mujer a Derechos humanos.

## 2026-11-05 10:55 - cartilla.enc
Procuraduria: dos lecciones nuevas con 13 preguntas situacionales, asignadas solo a los cargos cuyas funciones las mencionan. (1) "Metodologias de servicio a la ciudadania": caracterizacion, diagnostico de canales (ciudadano incognito, taller de desafio) y actualizacion del protocolo, para funciones sobre canales de atencion, caracterizacion, lenguaje claro y grupos de valor. (2) "Auditoria interna en la Procuraduria": informe de gestion de la Oficina de Control Interno del primer semestre de 2026 y auditoria a la Regional de Instruccion de Boyaca, para funciones de control interno, auditoria, autocontrol y planes de mejoramiento. Aparecen en "Lecciones segun las funciones de tu empleo".

## 2026-11-05 11:04 - cartilla.enc
Procuraduria: las dos lecciones nuevas (metodologias de servicio a la ciudadania y auditoria interna de la OCI) muestran una etiqueta verde "Nuevo" en la lista de lecciones del curso, en el capitulo y en el titulo de la leccion.

## 2026-11-05 11:06 - cartilla.enc
DIAN: la leccion "Rendicion de cuentas: Ley 1757 de 2015 y la estrategia 2026 de la DIAN" muestra la etiqueta verde "Nuevo" en la lista de lecciones del capitulo y en su titulo.

## 2026-11-05 11:20 - cartilla.enc
Procuraduria: revision de las citas del Decreto Ley 262 de 2000 contra el texto oficial (Funcion Publica). Se corrige el numeral del articulo 7 sobre la planta globalizada (era 32, es el 34) y la pregunta de experiencia ya no atribuye la definicion al articulo 6 del decreto (ese articulo trata la falta absoluta del Procurador): se atribuye a las preguntas frecuentes oficiales del concurso. El resto de las citas revisadas coincide con el texto.

## 2026-11-05 12:40 - cartilla.enc
Docentes: en las ~790 preguntas del banco, las cuatro opciones de respuesta ahora tienen un largo parecido (la diferencia mediana entre la mas larga y la mas corta es de ~11 %), para que no se pueda adivinar la correcta por su extension. Se reescribieron distractores y se acortaron respuestas correctas demasiado largas sin cambiar su contenido. La posicion de la respuesta correcta no cambia.

## 2026-11-05 17:05 - cartilla.enc
Docentes, cargo coordinador: nueva lección "Jornada, calendario y asignación académica" (Decreto 1850 de 2002, compilado en el Decreto 1075 de 2015: 40 semanas lectivas y 5 de desarrollo institucional, intensidad mínima semanal por nivel, jornada de docentes y directivos, 22 horas de asignación en secundaria y media) y 4 preguntas situacionales nuevas con sus explicaciones.

## 2026-11-05 19:30 - cartilla.enc
Procuraduría, capítulo Gestión documental: 18 temas nuevos basados en el Acuerdo 001 de 2024 del AGN (Acuerdo Único de la Función Archivística), con artículos citados textualmente, ejemplo de oficina, resumen "En palabras simples", caso y 3 preguntas situacionales cada uno. Base para todos los empleos con gestión documental (9 temas): mapa del Acuerdo, a quién obliga, vigilancia, comités, TRD y TVD, expediente electrónico e híbrido, transferencias y disposición final, conservación y preservación, acceso y reserva. Profundización solo para empleos cuya convocatoria menciona archivo, archivística o correspondencia (9 temas): Sistema Nacional de Archivos, RENAHC, BIC-CDA, archivos privados, fondos acumulados, derechos humanos y audiovisuales, reconstrucción de expedientes, expedientes pensionales e historias laborales, cámaras de comercio y curadores urbanos.

## 2026-11-05 20:40 - cartilla.enc
DIAN: nueva lección de repaso "Tríada misional a fondo: servicio, control y gestión de riesgos de cumplimiento" (Modelo de Gestión Institucional 2025, sec. 3.2.5, 3.3 y 3.3.1): complemento entre servicio y control, riesgo subjetivo, moral tributaria, gestión de riesgos en tiempo real con intervención preventiva, y NSGT/NSGA del CONPES 3993 de 2020. Incluye 2 casos con 6 preguntas situacionales y 2 fichas. Aparece en los mismos cargos que ya ven la lección del modelo.

## 2026-11-05 22:10 - cartilla.enc
Docentes, todos los niveles: nuevo capítulo "Estatuto docente: Decreto Ley 1278 de 2002" con 8 lecciones (quién es quién y función docente, concurso de méritos, lista de elegibles y nombramientos, período de prueba, Escalafón, los tres tipos de evaluación, deberes y prohibiciones, situaciones administrativas y retiro). Artículos citados textualmente, ejemplo de colegio, resumen "En palabras simples", lo que se pregunta en el examen y 24 preguntas situacionales con explicación.

## 2026-11-05 22:35 - cartilla.enc
Docentes, todos los niveles: nuevo capítulo "Cómo funciona el sistema escolar: Ley 715 de 2001 y Ley 115 de 1994" con 6 lecciones (competencias de la Nación, departamentos y municipios; institución educativa, centro educativo y niveles; funciones del rector; Fondo de Servicios Educativos; PEI, manual de convivencia y rol del educador; gobierno escolar con Consejo Directivo y Consejo Académico). Artículos citados textualmente, ejemplo de colegio, resumen "En palabras simples", "Para el examen" y 18 preguntas situacionales con explicación.

## 2026-11-05 23:05 - cartilla.enc
Docentes, todos los niveles: nuevo capítulo "Convivencia escolar: Ley 1620 de 2013 y Decreto 1965 de 2013" con 7 lecciones (conflicto, agresión y acoso; Comité Escolar de Convivencia; situaciones Tipo I, II y III; protocolo Tipo I; protocolo Tipo II; protocolo Tipo III; responsabilidades de docentes y rector y componentes de la Ruta de Atención Integral). Artículos citados textualmente, ejemplo de colegio, resumen "En palabras simples", "Para el examen" y 21 preguntas situacionales con explicación.

## 2026-11-05 23:40 - cartilla.enc
Docentes, todos los niveles: nuevo capítulo "Educación inclusiva: Decreto 1421 de 2017" con 5 lecciones (educación inclusiva y principios; DUA, currículo flexible y ajustes razonables; acceso, matrícula y no discriminación; PIAR y acta de acuerdo; informe anual, permanencia y corresponsabilidad de la familia). Artículos citados textualmente, ejemplo de aula, resumen "En palabras simples", "Para el examen" y 15 preguntas situacionales con explicación.

## 2026-11-05 23:58 - cartilla.enc
Docentes, directivos docentes: nuevo capítulo "Gestión directiva con la Ley 115: evaluación institucional, jornada y personero" con 3 lecciones (evaluación institucional anual y plan remedial; jornada escolar y calendario académico; personero de los estudiantes) y 8 preguntas situacionales con explicación. Solo aparece en el nivel de directivos docentes.

## 2026-11-06 00:20 - cartilla.enc
Docentes, todos los niveles: nuevo capítulo "Talleres de aula y rectoría: casos para decidir qué hacer" con 5 casos (estudiante con discapacidad que llega a mitad de año; ciberacoso en el grupo de WhatsApp; primer año como docente nombrado por concurso; rector y Fondo de Servicios Educativos; queja de una estudiante contra un docente). Cada caso trae el paso a paso, lo que no se hace y 3 preguntas para decidir (15 en total).

## 2026-11-05 23:25 - cartilla.enc
Docentes: nuevo capítulo «Práctica de aula: matemáticas con casos» (6 casos de aula con paso a paso y cita textual de los Estándares del MEN, más entrenamiento de razonamiento cuantitativo; 10 preguntas situacionales). Aparece para secundaria y media.

## 2026-11-05 23:45 - cartilla.enc
Docentes: nuevo capítulo «Práctica de aula: lengua castellana con casos» (6 casos de aula con paso a paso y cita textual de los Estándares del Lenguaje del MEN, más entrenamiento de lectura crítica con un texto analizado; 10 preguntas situacionales). Aparece para secundaria y media.

## 2026-11-06 00:05 - cartilla.enc
Docentes: nuevo capítulo «Práctica de aula: inglés con casos» (6 casos con paso a paso y cita textual de la Guía 22 del MEN, más lectura en inglés analizada; 10 preguntas situacionales). Aparece para secundaria y media.

## 2026-11-06 00:30 - cartilla.enc
Docentes: dos capítulos nuevos, «Práctica de aula: ciencias naturales con casos» y «Práctica de aula: ciencias sociales y ciudadanas con casos» (casos con paso a paso y cita textual de los Estándares del MEN, entrenamiento de razonamiento con datos y de hecho/opinión/argumento; 20 preguntas situacionales). Sociales y ciudadanas también aparece para preescolar y primaria.

## 2026-11-05 23:29 - cartilla.enc
Docentes: nuevo capítulo «Funciones del docente: lo que dice la norma, caso por caso» (áreas art. 23, PEI, plan de estudios, evaluación institucional, calendario, gobierno escolar, Ley 1098). Contenido enseñado con texto de la norma, paso a paso y preguntas.

## 2026-11-06 00:55 - cartilla.enc
Docentes: el capítulo «Tus funciones como docente de aula» se reescribió para enseñar el contenido: las 29 funciones, cada una con lo que dice la norma (cita textual de Ley 115, Ley 1620, Ley 1098 y Decreto 1421 cuando la hay), qué significa, caso, paso a paso, lo que no se hace y clave de examen; 16 preguntas situacionales.

## 2026-11-06 01:20 - cartilla.enc
Docentes: reescritos para enseñar el contenido los capítulos de funciones específicas de preescolar, primaria y docente de área (norma con cita textual cuando la hay, caso, paso a paso, lo que no se hace y clave de examen; preguntas situacionales nuevas en preescolar).

## 2026-11-06 01:50 - cartilla.enc
Docentes: reescritos para enseñar el contenido los capítulos de funciones del docente orientador, del coordinador y del rector o director rural (cada función con el texto de la norma —Ley 715, Ley 115, Ley 1620, Decreto 1965, Ley 1098, Decreto Ley 1278—, qué significa, caso, paso a paso, lo que no se hace y clave de examen; 12 preguntas situacionales nuevas). Corregida la clasificación de situaciones tipo I, II y III en el capítulo del docente de aula.

## 2026-11-06 02:15 - cartilla.enc
Docentes: nuevo capítulo «Evaluación de desempeño: cómo te evalúan cada año» (qué se evalúa y quién evalúa, los cinco principios, el proceso con carpeta de evidencias, la entrevista final, Formato A y plan de desarrollo; citas del Decreto Ley 1278, la Ley 715 y el Manual del MEN; 12 preguntas situacionales). Aparece para todos los niveles.

## 2026-11-06 03:05 - cartilla.enc
Docentes: cada aspirante ve solo lo que corresponde a su cargo según el manual de funciones. Los capítulos de práctica de aula (matemáticas, lengua, inglés, ciencias naturales, sociales) salen solo para el área que corresponde; el manual de títulos muestra solo el área del cargo; el manual de preescolar/primaria y el de rector/coordinador muestran solo el cargo; y las lecciones y preguntas de funciones del rector (Ley 715, Fondo de Servicios Educativos) ya no aparecen a docentes de aula.

## 2026-11-06 00:10 - sitio.pak
Página del concurso Docentes renovada con los datos oficiales del tablero de la CNSC: 31.163 vacantes, 90 entidades, 23 empleos con sus vacantes, las 7 etapas, cronograma preliminar, ponderación de pruebas, valoración de antecedentes, Ley 2418 y tips de inscripción. Se corrigieron cifras y preguntas frecuentes antiguas.

## 2026-11-06 00:20 - sitio.pak
Se restaura la versión anterior del sitio (del 4 de noviembre) porque la publicación de las 00:08 se armó con una copia local desactualizada y borraba cambios recientes del sitio. La página de Docentes se volverá a publicar sobre la versión correcta.

## 2026-11-06 00:30 - sitio.pak
Página del concurso Docentes: la sección «Docentes: lo que debes saber» se actualizó con los datos oficiales del tablero de la CNSC (31.163 vacantes, 90 entidades, 23 empleos, etapas, cronograma preliminar, pesos de las pruebas, valoración de antecedentes, Ley 2418 y tips de inscripción). Se retiró la información antigua (28.000 plazas, 82 entidades, nota de RTVC). El resto del sitio no cambió.

## 2026-11-06 00:45 - sitio.pak
Página del concurso Docentes: la sección informativa ahora copia la estructura del tablero oficial de la CNSC, en 10 pestañas (resumen, qué es la CNSC, vacantes con gráficas por empleo, fases y cronograma, ponderación con simulador de puntaje, Ley 2418, requisitos y funciones completas de los 23 empleos, valoración de antecedentes por grupo, entrevista y tips para participar). Solo cambia esa página.

## 2026-11-06 01:10 - cartilla.enc
Docentes: se quitaron las preguntas y los simulacros sobre las etapas del concurso, los antecedentes, el manual de funciones y títulos, y los capítulos «Tu cargo». Las preguntas de la cartilla quedan solo sobre contenido que se evalúa (normas, pedagogía, áreas, lectura crítica, razonamiento, gestión y competencias).

## 2026-11-06 01:20 - sitio.pak
Página Docentes: las pestañas del proceso pasan de barra deslizable a botones en dos filas, con efecto al pasar el mouse. Solo cambia esa página.

## 2026-11-06 01:30 - sitio.pak
Página Docentes: se quita la pestaña «Qué es la CNSC»; quedan 9 pestañas renumeradas. Solo cambia esa página.

## 2026-11-06 01:45 - sitio.pak
Página Docentes: ajuste de versión celular (tablas de ponderación y antecedentes sin desplazamiento horizontal, con el factor como encabezado de grupo). Solo cambia esa página.

## 2026-11-06 02:05 - sitio.pak
Página Docentes: el selector de empleo de la pestaña «Requisitos y funciones» pasa a ser un buscador que despliega los resultados hacia abajo mientras escribes (sin tildes ni mayúsculas, con teclado). Solo cambia esa página.

## 2026-11-06 12:00 - sitio.pak
Concurso docente: la evaluación de muestra de la página ahora tiene 10 preguntas situacionales de contenido profundo (convivencia, inclusión, matemáticas, lenguaje, lectura, cuantitativo, naturales); se quitaron las de etapas e inscripción.

## 2026-11-06 01:10 - sitio.pak
Concurso docente: la sección "Evaluación de muestra" se reemplaza por información del simulacro gratis (30 preguntas con respuesta razonada) y botones para crear cuenta gratis o entrar al panel. Solo cambia concursos/docentes.html.

## 2026-11-06 01:35 - sitio.pak
Concurso docente, simulador del puntaje final: ahora es evidente que el usuario escribe sus datos (pasos 1 y 2, casillas grandes con borde y "/ 100", barra deslizable, aporte en puntos por prueba, aviso del mínimo aprobatorio en aptitudes). Solo cambia concursos/docentes.html.

## 2026-11-06 02:05 - sitio.pak
Concurso docente, facilidad de uso para personas mayores: recuadro "Cómo usar esta página" con 4 pasos, botones A- / A / A+ para el tamaño de letra (se recuerda), pestañas más grandes con subtítulo y marca "Estás aquí", botones "Anterior / Siguiente" al final de cada tema, letra y contraste mayores y foco visible. Solo cambia concursos/docentes.html.

## 2026-11-06 02:30 - sitio.pak
SEO del concurso docente: título y descripción con 2026, CNSC, vacantes y requisitos; imagen propia para compartir (og-docentes.png) con texto alternativo; tres preguntas frecuentes nuevas (vacantes, peso de las pruebas, requisitos) en la página y en los datos estructurados; fecha de modificación y sitemap actualizados.

## 2026-11-06 02:50 - sitio.pak
SEO de CAR: título con 2026, descripción con "simulacro gratis" (antes decía evaluación de muestra), imagen propia para compartir (og-car.png) con texto alternativo y fecha del sitemap actualizada. Solo cambian concursos/corporaciones-autonomas-regionales.html, sitemap.xml y la imagen nueva.

## 2026-11-06 03:30 - sitio.pak
SEO del concurso docente: 23 páginas nuevas, una por empleo (/cargos/docentes/...), más un listado (/cargos/docentes/). Cada una trae vacantes, título requerido y alternativa, experiencia, funciones, peso de las pruebas, tabla de valoración de antecedentes, enlaces a los temarios gratis, preguntas frecuentes con datos estructurados y botones de pago/WhatsApp. Se agregan al sitemap (748 a 772 URLs) y se enlazan desde la pestaña "Requisitos y funciones" de la página de Docentes. Además, textos de precio de Docentes pasan a tuteo.

## 2026-11-06 04:00 - sitio.pak
Páginas por empleo docente en celular: las funciones generales quedan plegadas ("toca para verlas") y las específicas abiertas, y la tabla de antecedentes se ajusta mejor (la página pasa de unos 12.300 a unos 8.300 píxeles de alto). Solo cambian las 24 páginas de cargos/docentes.

## 2026-11-06 05:00 - sitio.pak
SEO del concurso docente: 121 páginas nuevas de vacantes en /vacantes-docentes/ (listado, 30 departamentos y 90 entidades territoriales). Cada página muestra las vacantes por entidad y por empleo, las reservadas para personas con discapacidad, enlaces a los requisitos de cada empleo, preguntas frecuentes con datos estructurados y botones de pago/WhatsApp. Datos del tablero de la CNSC (corte 14 de octubre de 2026), con las sumas verificadas contra los 31.163 totales y contra cada empleo. Se agregan al sitemap (772 a 893 URLs) y se enlazan desde la pestaña "Vacantes" de la página de Docentes. Solo cambian concursos/docentes.html, el sitemap y las páginas nuevas.

## 2026-11-06 05:30 - sitio.pak
SEO del concurso docente: página nueva "Concurso docente 2026: fechas, cronograma e inscripciones" (/concursos/docentes-fechas) con el cronograma preliminar del tablero de la CNSC, inscripciones, costo, pruebas, vigencia de las listas y preguntas frecuentes con datos estructurados. Se enlaza desde la pestaña Fases de Docentes y desde el listado de vacantes, y se agrega al sitemap (893 a 894 URLs).

## 2026-11-06 01:36 - sitio.pak
Las paginas de empleos docentes y vacantes por departamento se movieron a rutas planas dentro de concursos/ (concursos/docentes-empleos, docentes-empleo-*, docentes-vacantes, docentes-vacantes-*) porque el actualizador del servidor solo publica concursos/*.html planos y las carpetas cargos/docentes/ y vacantes-docentes/ daban 404. Enlaces, canonicals, JSON-LD y sitemap reescritos.

## 6 nov 2026, 11:40 — Tercer ebook gratis: Concurso docente 2026 (embudo completo)
- Nueva guía en PDF de 16 páginas "Concurso docente 2026: tu ruta, paso a paso" (cifras CNSC del 6-nov, cronograma, pruebas y pesos, cálculo de puntaje, 23 empleos, antecedentes, inscripción, documentos, plan de 4 semanas, enlaces para registrarse/pagar/ver el concurso y "Quiénes somos").
- Página de captación /guias/ebook-concurso-docente (mismo formulario y proceso que los otros ebooks: nombre, correo y WhatsApp, política de datos y términos obligatorios, mercadeo opcional), con tarjeta en /guias y entrada en el sitemap.
- Servidor (php.pak): ebook id "doc" en _suscripcion.php y descargar.php (enlace firmado de 30 días; si el PDF no está en el servidor, redirige al PDF del repositorio), marcador {enlace_ebook_doc} en el correo masivo y el bot ahora dice que hay tres ebooks gratis.
- PDF agregado al repositorio en ebook/guia-concurso-docente-2026.pdf.

## 6 nov 2026, 13:40 — Docentes: 30 lecciones con contenido real y normas textuales
- Se reescriben 30 lecciones de la cartilla Docentes que solo traían el esquema (Qué evalúa / Qué debes estudiar / Cómo te lo preguntan). Ahora explican, dan el procedimiento paso a paso y citan la norma literal, para que nadie tenga que buscar la ley aparte.
- Docente, gestión: planeación y organización; competencias pedagógicas y didácticas (DUA, Decreto 1421); evaluación del aprendizaje (SIEE, Decreto 1075); participación y seguimiento; recursos pedagógicos; comunicación institucional (CPACA art. 14, Ley 1581 art. 7); comunidad y entorno (consejo de padres, Ley 1620, Ley 1098).
- Orientador: 8 lecciones (Ley 1620 arts. 13, 19, 29 a 33; Decreto 1965 arts. 39 a 45, protocolos Tipo I, II y III).
- Directivos: 8 lecciones (Ley 115 arts. 73 y 142 a 145; Ley 715 art. 10; Decreto 1075 fondo de servicios educativos y consejo de padres; Decreto Ley 1278 art. 6).
- Competencias comportamentales: 7 lecciones (liderazgo, comunicación, trabajo en equipo, negociación y mediación, compromiso, iniciativa, orientación al logro) con lo que dice el Anexo técnico 2026 sobre la entrevista (10 %, clasificatoria, rúbrica con conductas observables) y el método STAR.
- Control: cada fragmento citado se verifica por programa contra el texto del artículo (falla si no aparece literal). Se cargó la cartilla en navegador sin errores, ida y vuelta de cifrado verificada.
- Cambio en 2 lecciones de Directivos (Ejecución y Comunidad): se condensó el texto largo previo; se perdieron los apartados sobre Decreto 915 de 2016 y el concurso.
- Solo cambia cartilla.enc (bloque DOCDATA y su copia comprimida). Para volver atrás: revertir este commit.

## 6 nov 2026, 14:05 — Docentes: se restaura texto previo en 8 lecciones
- La publicación de las 13:40 reemplazó por completo 30 lecciones; en 8 de ellas la versión nueva quedó más corta que la anterior (Orientador: protocolos y participación; Directivos: planeación, ejecución, talento humano, comunicación y comunidad; Competencias: trabajo en equipo) y se había perdido material (p. ej. Decreto 915 y el concurso, Mérito y Constitución art. 125, ley y manual de convivencia).
- Se agrega al final de esas 8 lecciones el bloque "Para profundizar" con los apartados anteriores, sin los párrafos de esquema repetidos ni el resumen de tipos de situaciones "(verifica)", que ahora está citado textual del Decreto 1965.
- Solo cambia cartilla.enc. Para volver atrás: revertir este commit.

## 6 nov 2026, 14:20 — Ebook concurso docente: se entrega solo por correo
- Al registrarse en /guias/ebook-concurso-docente ya no empieza ninguna descarga directa ni aparece botón de descarga. El mensaje de confirmación dice: "¡Listo! El ebook fue enviado a tu correo electrónico (correo)". El PDF se baja únicamente desde el botón del correo (enlace firmado de 30 días).
- Si el correo no se pudo enviar, se muestra que el registro quedó listo y se pide escribir por WhatsApp (no se ofrece descarga).
- La página cambia el botón a "Recibir el ebook gratis en mi correo" y el texto "la descarga empieza al instante" a "te enviamos el ebook al instante a tu correo".
- Confirmación por enlace (confirmar.php) y respuesta de la API (_suscripcion.php): solo para el ebook "doc"; los ebooks de Procuraduría y comportamentales no cambian.
- Nota: el PDF sigue en el repositorio público (ebook/guia-concurso-docente-2026.pdf) porque el enlace del correo lo sirve desde ahí. Quien conozca esa dirección puede bajarlo sin el correo.
- Archivos: php.pak (_suscripcion.php, confirmar.php) y sitio.pak (guias/ebook-concurso-docente.html). Para volver atrás: revertir este commit.

## 6 nov 2026, 14:40 — Ebook docente: el PDF se sirve desde Google Drive y sale del repositorio
- El enlace firmado del correo (descargar.php) ahora lleva al PDF en Google Drive (carpeta EBOOKS CONCURSOS DEL ESTADO, compartido solo con quien tenga el enlace). Ya no apunta a GitHub.
- Se elimina ebook/guia-concurso-docente-2026.pdf del repositorio público, así que ya no hay una copia descargable ahí (queda en el historial de commits anteriores).
- Solo cambia php.pak (descargar.php). Para volver atrás: revertir este commit.

## 6 nov 2026, 14:50 — Ebook docente: el botón del correo descarga de inmediato desde nuestro dominio
- descargar.php: si el PDF aún no está en el servidor, lo trae una sola vez del respaldo en Google Drive, lo guarda en ce_data/ebook y lo entrega directo (Content-Disposition: attachment). La persona toca el botón del correo y el PDF empieza a bajar al instante, sin pasar por la pantalla de Drive. Si el servidor no puede traerlo, mantiene la redirección a Drive como respaldo.
- Solo cambia php.pak (descargar.php). Para volver atrás: revertir este commit.

## 6 nov 2026, 15:30 — Docentes: lectura crítica y razonamiento cuantitativo con contenido completo (y ahora visibles)
- Hallazgo: los capítulos "Lectura crítica en el contexto escolar" y "Razonamiento cuantitativo en el aula" existían en la cartilla pero no estaban asignados a ningún nivel (doc-pri, doc-sec, doc-ori, doc-dir, doc-todos), así que nadie los veía. Se agregan a CORE de DOCAPP: ahora aparecen en los cinco niveles, con sus 18 y 19 preguntas.
- Lectura crítica: de 3 lecciones de unos 300 caracteres a 6 de 1.600 a 3.000: tres niveles de lectura (con ejemplo resuelto), tesis, argumentos y errores de razonamiento, lectura de tablas y gráficos (tabla de matrícula con cuentas), tipos de texto escolar (circular, acta, informe, norma, noticia), estrategia en la prueba (tiempo, descarte, distractores) y práctica guiada con tres casos.
- Razonamiento cuantitativo: de 3 lecciones a 6: promedio ponderado y nota mínima, porcentajes y variaciones (puntos porcentuales), proporciones y regla de tres, cálculo a mano sin calculadora (el Anexo técnico prohíbe calculadoras), media, mediana, moda y probabilidad simple, y cinco problemas típicos de colegio resueltos paso a paso.
- Ancla: Anexo técnico 2026, num. 2 (la prueba de aptitudes y competencias básicas incluye lectura crítica y razonamiento cuantitativo; eliminatoria con mínimo 60 docentes y 70 directivos).
- Control: cada cuenta de los ejemplos y de las prácticas se verificó por programa; la cartilla carga sin errores y los dos capítulos aparecen en los cinco niveles; ida y vuelta de cifrado verificada.
- Solo cambia cartilla.enc. Para volver atrás: revertir este commit.

## 6 nov 2026, 16:05 — Docentes: matemáticas y lengua castellana, 6 lecciones nuevas en cada una
- Matemáticas (esp-mat, de 8 a 14 lecciones): estándares textuales de básica secundaria por pensamiento (numérico, variacional, espacial, métrico y aleatorio); pensamiento numérico con ejemplos y errores típicos (fracciones, potencias, signos); pensamiento variacional (proporcionalidad, función lineal, ecuaciones, patrones); espacial y métrico (áreas, volúmenes, Pitágoras, Tales); datos, gráficos y probabilidad; y resolución de problemas y planeación de la clase (fases de Pólya, ejemplo de planeación, evaluación formativa).
- Lengua castellana (esp-len, de 8 a 14): producción textual como proceso (con estándares textuales y rúbrica), comprensión e interpretación (estrategias antes, durante y después, preguntas de tres niveles), literatura y plan lector, medios y ética de la comunicación, gramática y ortografía en el enfoque comunicativo (por qué/porque, sino/si no, tildes, puntuación) y planeación y evaluación de la clase.
- Las lecciones anteriores se conservan; las nuevas se agregan al final. Cada estándar citado se verificó literal contra el documento del Ministerio (Estándares 2006). Las cuentas de los ejemplos se verificaron por programa. Los estándares de matemáticas se agrupan por pensamiento y por la básica secundaria (6.º a 9.º) y no por pares de grados, porque el texto fuente del PDF mezcla las columnas.
- Solo cambia cartilla.enc. Para volver atrás: revertir este commit.

## Docentes: ingles, sociales y ciencias naturales con 14 lecciones nuevas
- esp-ing +5 (meta B1 y escala MCE, estandares por habilidad con citas literales, enfoque comunicativo, correccion y evaluacion de las cuatro habilidades, lectura y escritura con estrategias).
- esp-soc +4 (estandares de ciencias sociales, competencias ciudadanas, fuentes historicas y causalidad, geografia y mapas).
- esp-nat +5 (estandares de ciencias naturales, indagacion con ejemplo, seguridad y residuos, modelos y problemas, educacion ambiental y PRAE). Visible tambien en fisica, quimica y biologia (comparten el bloque base).
- Todas las citas de estandares se verificaron contra el texto oficial (assert). Ninguna leccion existente se modifico. Solo cambia cartilla.enc.

## Docentes: religion, etica, educacion fisica, filosofia, economia, tecnologia y artes (+15 lecciones)
- esp-rel +2, esp-eti +3, esp-efi +2, esp-fil +2, esp-eco +2, esp-tec +1, esp-art +1 (artes comparte base con musica, danza, escenicas y plasticas).
- Citas literales solo de Ley 115 de 1994 (arts. 14, 23, 24, 25, 31, 32), verificadas por assert. No hay texto oficial de estandares de artes/EF/religion/filosofia/tecnologia en el Drive; cuando el usuario los suba se amplian con citas.
- Solo cambia cartilla.enc; ninguna leccion previa se toco.

## Docentes: preescolar y primaria (+7 lecciones)
- esp-pre +4 (definicion y fines, objetivos del art. 16, ingreso sin pruebas y edad de transicion, valoracion cualitativa) y esp-prim +3 (objetivos del ciclo, planeacion con proyectos y multigrado, evaluacion y retroalimentacion).
- Citas literales de Ley 115 (arts. 15, 16, 17, 21) y Decreto 1075 de 2015 (arts. 2.3.3.2.2.1.4, 2.3.3.2.2.2.1, 2.3.3.2.2.3.4, 2.3.3.2.2.3.5), verificadas por assert. Solo cambia cartilla.enc.

## Aviso para cualquier Claude que edite la cartilla
- cartilla.enc es un solo archivo cifrado: cada commit lo reemplaza completo. Antes de editar: `git pull`, descifrar el cartilla.enc ACTUAL del repo (inverso de /tmp/qa/enc2.py) y trabajar sobre ese HTML; nunca sobre un HTML de trabajo anterior, porque se perderian las lecciones agregadas despues.
- Antes de cada push: `git fetch` y confirmar que no hay commits nuevos; si los hay, volver a aplicar los cambios sobre la version nueva.
- Despues de publicar: verificar que cada bloque tenga >= lecciones y >= caracteres que antes.

## Docentes: rector, coordinador y director rural (+9 lecciones)
- esp-rec +4 (funciones Ley 715 art. 10 con casos, Fondo de Servicios Educativos, Consejo Directivo vs Consejo Academico, evaluacion y permanencia), esp-coo +3 (alcance del cargo, ruta de convivencia, apoyo academico), esp-dru +2 (responsabilidad y diferencia con rector, escuela rural y comunidad).
- Citas literales de Ley 715 (arts. 10, 11), Decreto Ley 1278 (art. 6) y Decreto 1075 (arts. 2.3.3.1.5.6, .5.7, .5.8, 2.3.3.2.2.3.5), verificadas por assert. Solo cambia cartilla.enc.

## Docentes: manual de funciones (+6 lecciones)
- man-ori +2 (funciones del orientador con casos; registro, confidencialidad y articulacion), man-dir +2 (funcion general de directivos; asignacion de funciones), man-sec +2 (no licenciados y periodo de prueba; funciones del docente de secundaria).
- Citas literales de la Resolucion MEN 3842 de 2022 (Anexo tecnico I: 1.1, 2.2.3, 3.7, 3.8), verificadas por assert. Solo cambia cartilla.enc.

## Docentes: Sobre el concurso, +7 lecciones de la prueba
- Bloque prueba +7: reclamaciones (2.7), ajustes razonables (2.2), experiencia traslapada y no doble contabilizacion (5.1.7-5.1.8), calculo del puntaje de experiencia con ejemplo (5.1.10), relacion con el empleo y sin ventaja territorial (5.1.9), desempate y vigencia de la lista, periodo de prueba (8).
- Citas literales del Anexo tecnico Docentes y Directivos Docentes 2026, verificadas por assert. Los valores por año de los ejemplos son ilustrativos y asi se dice en la leccion. Solo cambia cartilla.enc.

## Docentes: fisica, quimica y biologia (+9 lecciones)
- esp-fis +3 (mecanica con problemas, masa/peso/densidad, electricidad-magnetismo-gravitacion), esp-qui +3 (estructura de la materia, reacciones y mol, niveles de representacion), esp-bio +3 (celula y transporte, genetica, ecosistemas y energia).
- Estandares citados literalmente del documento de Ciencias Naturales (MEN 2004), verificados por assert; todos los calculos numericos se comprobaron en codigo. Solo cambia cartilla.enc.

## Docentes: refuerzo de lecciones por nivel en gestion academica y comunitaria (+5)
- fa-ga +4 (dominio curricular preescolar/primaria, planeacion secundaria/media, pedagogicas secundaria/media, evaluacion preescolar/primaria) y fa-gco +1 (interaccion con la comunidad en media). Cada una lleva su campo niv (doc-pri o doc-sec) para que solo la vea ese nivel.
- Citas literales de Ley 115 (arts. 16, 21, 30) y Decreto 1075 (arts. 2.3.3.3.3.1, .3.3, .3.4, .3.5, .3.6), verificadas por assert. Solo cambia cartilla.enc.

## Docentes: bloque general del manual (+5 lecciones)
- manual +5: siete competencias comportamentales en situaciones, licenciado y tecnologo (3.1), titulos extranjeros/registro calificado/habilitacion (3.2-3.3), saberes previos y evaluacion de desempeño (3.4 y 3.6), perfil de media tecnica (3.5).
- Citas literales de la Resolucion MEN 3842 de 2022 (Anexo tecnico I: 2.1.2, 3.1 a 3.6), verificadas por assert. Solo cambia cartilla.enc.

## Cambio del numero de WhatsApp en todo el sitio
- Numero anterior 316 698 2472 (wa.me/573166982472) -> nuevo 312 690 8321 (wa.me/573126908321).
- sitio.pak: 897 de 968 archivos (paginas, guias, cargos, terminos). php.pak: 6 de 16 (correo del ebook, correos de acceso, chat con la IA, suscripcion, lib). cartilla.enc: 28 apariciones (enlaces y textos). Mismo largo en bytes, asi que no cambian offsets de la cartilla.
- NO se tocaron constantes numericas de funciones hash (por ejemplo 3266489909), que no son telefonos.
- Quedan fuera del repo y deben revisarse a mano: imagenes con el numero impreso, PDF/ebooks en Drive, textos de Facebook, perfil de WhatsApp Business, y cualquier numero guardado en la base o en ajustes del servidor.

## Vuelve el numero de WhatsApp 316 698 2472 (revierte el cambio al 312 690 8321)
- Motivo: el WhatsApp 312 690 8321 quedo "en revision" por varios registros seguidos y no recibe mensajes de la pagina; el 316 698 2472 tiene la cuenta restaurada con grupos y chats. Medida temporal: se devuelve el numero para no perder ventas.
- Se revirtio el commit 99b96e1 (sitio.pak, php.pak, cartilla.enc quedan como en b36ac1a). No hay otros cambios posteriores a ese commit, asi que la reversion es exacta. Se verifico HMAC de los tres paquetes: 0 apariciones del 312 y todas las del 316.
- Cuando el 312 690 8321 salga de revision y Ariel lo confirme, repetir el reemplazo (ver entrada anterior "Cambio del numero de WhatsApp en todo el sitio").
- Fuera del repo (PDF en Drive de las guias docente/Procuraduria/comportamentales) siguen con 312 690 8321: hay que volver a corregirlos si el cambio dura.

## SEO: titulos y descripciones mas cortos y con el concurso al inicio (186 paginas)
- Solo cambia sitio.pak, y dentro de el unicamente las etiquetas <title> y <meta name="description"> de 186 paginas; el resto de cada archivo es identico (se verifico comparando cada archivo contra el publicado). No cambian aspecto, textos visibles, enlaces ni imagenes.
- cargos/procuraduria (126): el titulo pasa de "Cargo · Dependencia · Procuraduría" a "Procuraduría 2026 · Cargo · Dependencia" (se conserva el "(2)" de los repetidos). cargos/dian (2): "DIAN 2676 · Cargo · Dependencia". concursos (Docentes): "Concurso docente 2026 · Empleo: requisitos y vacantes".
- Descripciones: 48 que pasaban de 160 caracteres quedan dentro del limite (en las de vacantes se quito la frase final "Mira cuantas hay en cada empleo."; se reescribieron guias/prueba-el-metodo y concursos/examen-estado-abogados). Ningun titulo nuevo repetido.
- Motivo: Search Console (6/11) mostraba titulos cortados en los resultados. Los titulos siguen siendo largos (en Google se corta el final, que es la dependencia); lo importante queda al inicio.
- Lo que Google rechazo ("Rastreada: sin indexar") y sigue pendiente, con aprobacion de Claudia antes de tocar: guias/noticias-concursos y dos cargos DIAN (gestor-ii-administracion-de-cartera-y-recaudo-devoluciones, inspector-i-gestion-del-riesgo-y-programas). guias/simulacro-dian-2676 y los otros guias/simulacro-* son paginas de paso con noindex a proposito: no tocarlas.
- Para otro Claude: si vas a editar sitio.pak, parte del sitio.pak actual del repo (no de una copia local) y no pises estas etiquetas. Para volver atras: revertir este commit.

## Docentes: capitulo nuevo de etica, psicotecnica y evaluacion, y ayudas visuales en Decreto 1278 y Convivencia
QUE SE HIZO
- Cartilla Docentes (cifrada en cartilla.enc). Tres capitulos nuevos, entre las competencias comportamentales y lectura critica: "etica" (Etica y ciudadania, 8 lecciones, 33 preguntas), "psico" (Prueba psicotecnica y entrevista, 6 lecciones, 24 preguntas) y "evaprend" (Evaluar para aprender: Decreto 1290, SIEE y evaluacion formativa, 6 lecciones, 23 preguntas). Se agregaron a CORE de DOCAPP, asi aparecen en todos los perfiles docentes.
- Mapas conceptuales y diagramas de flujo dentro de las lecciones de los tres capitulos nuevos y de nor-1278 (ingreso, periodo de prueba, escalafon, evaluaciones, deberes) y nor-conv (ruta, Tipo I/II/III, comite, conflicto/agresion/acoso). Tres videos cortos con voz femenina latinoamericana neutra (Piper es_MX) incrustados en base64 en etica, nor-1278 y nor-conv (1 min 20 s a 1 min 45 s).
- Verificado antes de subir: los demas bloques quedaron identicos; solo cambian nor-1278 y nor-conv (lecciones intactas, solo se insertaron figuras) y la linea CORE. Preguntas: 798 -> 878. Descifrado de ida y vuelta igual al HTML candidato. Prueba en Chrome a 400 px sin desbordes y videos con duracion correcta.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (sha igual a la base), se insertaron los bloques con scripts de /tmp/work (etica_data.py, psico_data.py, evalu_data.py, visuals.py, build2.py y build5.py), se cifro con la clave de .ce_key y se verifico. Antes de editar: git pull y descifrar el cartilla.enc actual, no partir de copias locales.
- Contenido de psicotecnica y entrevista basado en el Anexo tecnico CNSC 2026 (nums. 2.1, 2.2 y 6); el art. 4 del Decreto 1278 va parafraseado (no se pudo citar literal). Evaluacion basada en Decreto 1290 de 2009 compilado en el 1075 de 2015, seccion 3; sin cifras de asistencia (las define cada colegio).

QUE FALTA
- Videos para psico y evaprend; mapas y flujos en los capitulos de gestion academica por cargo (aula, orientador, directivo); leccion corta de TIC. Esperar los ejes tematicos del ICFES antes de agregar Constitucion, derecho administrativo o Ley 2383 de 2025. Voz: es Piper es_MX (no hay voz colombiana disponible).

## Docentes: mapas y flujos en evaluacion de desempeno y educacion inclusiva
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): 4 figuras nuevas dentro de lecciones existentes. ev-des: mapa de los cinco principios (leccion 2) y flujo de los cuatro momentos de la evaluacion (leccion 4). nor-incl: flujo de matricula de un estudiante con discapacidad (leccion 3) y flujo del PIAR al acta de acuerdo (leccion 4).
- Solo se insertaron figuras: el texto de las lecciones y las preguntas no cambiaron (verificado bloque por bloque contra lo publicado). Prueba en Chrome a 400 px sin desbordes.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert de ida y vuelta, se insertaron las figuras con visuals.py (flow y cmap) y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Mapas y flujos en gestion academica por cargo (aula, orientador, directivo), nor-715, nor-dir y nor-casos; leccion corta de TIC; videos para psico y evaprend.

## Docentes: mapas y flujos en gestion academica de aula, orientador y directivo
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): 5 figuras nuevas dentro de lecciones existentes. fa-ga: flujo "de donde baja tu planeacion" (leccion 3) y mapa de las cuatro ideas pedagogicas (leccion 5). fo-ga: mapa de articulacion del orientador y funciones del art. 32 de la Ley 1620 (leccion 1). fd-gd: flujo de seis pasos para planear con la Guia 34 (leccion 1) y mapa "cada asunto lo decide la instancia competente" (leccion 2).
- Solo se insertaron figuras: texto de lecciones y preguntas intactos (verificado bloque por bloque contra lo publicado). Prueba en Chrome a 400 px con perfiles primaria, matematicas, orientador y rector, sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se insertaron las figuras con visuals.py justo despues del parrafo que las explica y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en las lecciones especificas por nivel de fa-ga (preescolar y primaria, secundaria y media), en fo-ga restante, fd-ga, fd-gad y fd-gco, nor-715, nor-dir y nor-casos; leccion corta de TIC; videos para psico y evaprend.

## Docentes: videos de psicotecnica y evaluacion, figuras por nivel y 4 figuras de normatividad/directivos
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): video narrado de ~90 s al inicio de los capitulos "Prueba psicotecnica y entrevista" y "Evaluar para aprender". Cinco flujos especificos por nivel en fa-ga (secundaria y media, preescolar y primaria, conducta en clase, evaluar en primeros grados, reclamo de nota). Cuatro figuras nuevas: mapa de niveles y establecimientos (nor-715), mapa de funciones del rector (nor-715), flujo de evaluacion institucional anual (nor-dir) y flujo del orden del gasto en 8 pasos (fd-gad).
- Solo se agregaron videos y figuras: texto de lecciones y preguntas intactos (verificado bloque por bloque). Prueba en Chrome a 400 px sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert de ida y vuelta, se agregaron las figuras con visuals.py y los videos (mp4 en base64, voz Piper es_MX) y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en fd-ga, fd-gco, fo-gad, fo-gco y nor-casos; videos para otros capitulos; leccion corta de TIC solo si se pide.

## Docentes: 9 figuras en talleres de casos y gestion directiva/orientador
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): 5 flujos en los talleres de nor-casos (discapacidad a mitad de ano, ciberacoso, periodo de prueba, Fondo de Servicios Educativos, queja contra docente); fd-ga flujo "de los resultados a las decisiones"; fd-gco flujo de queja publica en redes y mapa de situaciones Tipo I, II y III; fo-gco mapa de la red de apoyo del orientador.
- Solo figuras: texto de lecciones y preguntas intactos (verificado bloque por bloque). Prueba en Chrome a 400 px sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se agregaron las figuras con visuals.py (flow y cmap) y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en fo-gad; videos para otros capitulos.

## Docentes: 2 figuras en gestion administrativa del orientador (fo-gad)
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): fo-gad leccion 1 mapa de uso seguro y reservado de recursos de orientacion; leccion 2 flujo de seguimiento de un caso de convivencia (acta, verificacion, escalamiento o remision).
- Solo figuras: texto y preguntas intactos. Prueba en Chrome sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se agregaron las figuras con visuals.py y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en fa-gad, fa-gco, fo-ga restante, antecedentes, cc, manual y fun-norm; videos para otros capitulos.

## Docentes: 13 figuras en aula (fa-gad, fa-gco), orientador (fo-ga), competencias y funciones del docente
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): fa-gad flujo para elegir un recurso y mapa del gobierno escolar; fa-gco flujo ante un padre molesto, flujo de proyecto con la comunidad y flujo del proyecto del agua (media); fo-ga mapa de protocolos Tipo I, II y III y flujo del Tipo III; cc flujo de escucha activa y de mediacion en 7 pasos; fun-norm flujos de evaluacion institucional y calendario, mapa de representacion estudiantil, flujos de sospecha de maltrato y de acceso/permanencia.
- Solo figuras: texto y preguntas intactos (verificado bloque por bloque). Prueba en Chrome a 400 px sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se agregaron las figuras con visuals.py y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en antecedentes (ant-*), manual y el resto de lecciones de cc y fun-norm; videos para otros capitulos.

## Docentes: 8 figuras en antecedentes (todos los cargos) y competencias comportamentales
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): mapas "como se reparten los 100 puntos" en ant-aula, ant-ori y ant-dir (rector, coordinador, director rural), con topes y puntos por factor; en cc, flujos del metodo STAR (liderazgo), reparto de tareas (trabajo en equipo) y metodo de la iniciativa.
- Solo figuras: texto y preguntas intactos (verificado bloque por bloque). Prueba en Chrome a 400 px sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se agregaron las figuras con visuals.py (flow y cmap) y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en manual y lecciones sueltas de cc y fun-norm; videos para otros capitulos.

## Docentes: 7 figuras en funciones del docente (fun-norm), manual y competencias
QUE SE HIZO
- Cartilla Docentes (cartilla.enc): fun-norm mapa de las nueve areas obligatorias (Ley 115 art. 23), flujo para modificar el PEI y flujo para cambiar el plan de estudios; cc flujo del ciclo de mejora SMART; manual mapa de las 7 competencias comportamentales y flujos de titulos habilitantes y de quien es licenciado.
- Solo figuras: texto y preguntas intactos (verificado bloque por bloque). Prueba en Chrome a 400 px sin errores.

COMO SE HIZO (para continuar)
- Se descifro el cartilla.enc vigente (igual a la base), se reserializo DOCDATA con assert, se agregaron las figuras con visuals.py y se cifro con la clave de .ce_key. Antes de editar: git pull y descifrar el cartilla.enc actual.

QUE FALTA
- Figuras en lecciones sueltas (cc 4, manual restante, fun-norm restante, fa-ga restante); videos para otros capitulos.

## 7 nov 2026, 14:10 — Publicidad: calendario de 14 días (7 al 20 de noviembre), 3 publicaciones diarias
QUE SE HIZO
- En la sección Publicidad del admin se agregan 42 publicaciones (solo Procuraduría y Docentes), 3 por día, del sábado 7 al viernes 20 de noviembre de 2026: 6 en la semana del 2 al 8 (días 7 y 8), 21 en la semana del 9 al 15 y 15 en la semana del 16 al 22 (hasta el 20).
- Mezcla con marketing de contenidos: noticias de calendario, contenido útil (puntaje, reclamaciones y apelación, funciones, requisitos y competencias del empleo 4SU-11; etapas, normas, PIAR y DUA, convivencia escolar y consejos de estudio en Docentes), retos con respuesta a las 9:00 p. m., encuestas y piezas de transparencia sobre lo que se vende.
- Cada una lleva imagen de feed (4:5) y de historia (9:16), con ilustración y la palabra del concurso en grande, y textos para página, grupos, WhatsApp, historia, estado y respuesta a comentarios.
COMO SE HIZO
- Parche sobre el cartilla.enc ya publicado (commit db20e5b): se descifró, se agregaron las semanas al JSON de pub-data (id 2026-11-09 y 2026-11-16, y las 6 publicaciones de los días 7 y 8 a la semana 2026-11-02) y se volvió a cifrar. Control: el resto de la cartilla queda idéntico, las semanas anteriores no cambian y el cifrado ida y vuelta coincide.
QUE FALTA
- Verificar en la plataforma oficial las fechas de la Procuraduría el día anterior a cada pieza de calendario (7, 9, 11, 12, 16, 17 y 20 de noviembre) y confirmar el texto del art. 40 del Decreto 1965 de 2013 antes de la pieza del 16.
- Confirmar si existe simulacro gratis de Procuraduría (los textos de respuesta lo ofrecen).

## 7 nov 2026, 14:45 — Publicidad: corrección de fechas de Docentes y nuevo diseño de las 42 piezas
QUE SE HIZO
- Se corrige la información de Docentes con la fuente oficial (página de la CNSC y Resolución 11673 del 6 de noviembre de 2026): la inscripción para personas con discapacidad va del 23 de noviembre de 2026 al 15 de enero de 2027, con más de 2.200 vacantes reservadas. Se quitan las fechas no confirmadas que venían de medios ("Ene–Feb 2027" y "segundo semestre de 2027") de la pieza del calendario, "no estudies a última hora" y "errores al estudiar", y de sus textos.
- Nuevo diseño de las 42 imágenes (feed y historia) de Procuraduría y Docentes: cada concurso con el estilo de color y letra de su entidad (Docentes azul y amarillo; Procuraduría azul marino y dorado), sin logos; fondos blancos y azules intercalados con degradado, textura y brillos; más espacio entre textos y cuadros; se quitan tarjetas que repetían lo del cuadro principal; las historias respetan las zonas seguras.
COMO SE HIZO
- Parche sobre el cartilla.enc ya publicado (commit 9976555): se descifró, se reemplazaron por id las 42 publicaciones de pub-data (textos de Docentes corregidos e imágenes nuevas) y se volvió a cifrar. Control: la semana del 26 de octubre y las 17 primeras publicaciones de la semana del 2 de noviembre quedan idénticas; el resto del cartilla.enc no cambia.
QUE FALTA
- Verificar en la plataforma oficial las fechas de la Procuraduría el día anterior a cada pieza de calendario (9, 11, 12, 16, 17 y 20 de noviembre) y confirmar si existe simulacro gratis de Procuraduría.
- Las fechas de inscripción general y de pruebas de Docentes las anunciará la CNSC; actualizar las piezas cuando salgan.

## 2026-11-07 · Cartilla Docentes: ampliación del área de matemáticas
QUE SE HIZO: en el capítulo «Tu área: matemáticas» se agregaron 30 preguntas nuevas (de 15 a 45) y la lección «Grados 10.° y 11.°: lo que cambia en la media».
COMO SE HIZO: se anexaron al final del capítulo (sin mover las lecciones existentes, para conservar el avance de los usuarios). Preguntas de caso con enunciado largo y tres opciones plausibles, por pensamiento (numérico, variacional, espacial y métrico, aleatorio, didáctica).
QUE FALTA: citar textualmente los estándares de 10.° y 11.° (hoy parafraseados); ampliar «Práctica de aula: matemáticas con casos» (10 preguntas); actualizar fechas cuando la CNSC anuncie inscripción general y pruebas.

## 2026-11-07 · Cartilla Docentes: estándares textuales de 10.° y 11.° en matemáticas
QUE SE HIZO: la lección «Grados 10.° y 11.°: lo que cambia en la media» ahora cita textualmente los estándares de décimo a undécimo por pensamiento (numérico, variacional, espacial, métrico y aleatorio) del MEN (2006). Se quitaron menciones que no están en los estándares (sistemas de ecuaciones, volúmenes).
COMO SE HIZO: se tomó el texto del PDF oficial de los Estándares Básicos de Competencias en Matemáticas y se reemplazó la lección parafraseada; sin mover lecciones ni preguntas.
QUE FALTA: ampliar «Práctica de aula: matemáticas con casos»; actualizar fechas cuando la CNSC anuncie inscripción general y pruebas.

## 2026-11-07 · Cartillas: letrerito «Nuevo» para contenido nuevo
QUE SE HIZO: la cartilla Docentes muestra la etiqueta «NUEVO» en el capítulo (inicio), en cada lección nueva (lista y encabezado) y «N NUEVAS» en el botón de práctica. Quedaron marcadas la lección de grados 10.° y 11.° y las 30 preguntas nuevas de matemáticas.
COMO SE HIZO: campo `nuevo` en capítulo, lección o pregunta de los datos; la cartilla lo lee al armar los capítulos y pinta la etiqueta (estilo propio inyectado). Sin mover lecciones ni avance de usuarios.
QUE FALTA: aplicar el mismo mecanismo en las cartillas DIAN y Procuraduría; regla acordada: todo contenido nuevo en cualquier concurso lleva «Nuevo». Retirar la etiqueta cuando deje de ser novedad.

## 2026-11-07 · Cartillas: el audio de la página lee pesos y no dólares
QUE SE HIZO: el audio de página, de resúmenes y de videos con voz de todas las cartillas (Docentes, DIAN y Procuraduría) ahora lee los valores con "$" como pesos (ej. "$4.500.000" se lee «4500000 pesos»; "$3,5 millones" como «3,5 millones de pesos»; "COP" como «pesos colombianos»).
COMO SE HIZO: un script al inicio del archivo intercepta speechSynthesis.speak y reescribe el texto antes de que suene; no toca el texto que se ve en pantalla.
QUE FALTA: confirmar escuchando con una voz real en el celular.

## 2026-11-07 · Cartillas DIAN y Procuraduría: explicaciones de los casos en su pregunta correcta
QUE SE HIZO: en la cartilla DIAN más de 100 de las 167 explicaciones completas de los casos aparecían en la pregunta equivocada (la respuesta marcada como correcta sí estaba bien). Se reasignaron todas a su pregunta, en los casos y en el simulacro. Procuraduría usaba el mismo sistema y quedó con la misma corrección.
COMO SE HIZO: las explicaciones se asignaban por posición del caso (ej. "58.0") y al agregar casos las posiciones se corrieron. Ahora la clave es el texto del caso y de la pregunta, así que no se descuadra aunque se agreguen casos. Se verificó cargando la cartilla en un navegador: 1.429 preguntas DIAN revisadas, las 167 explicaciones caen en su pregunta.
QUE FALTA: ampliar explicaciones muy cortas (algunas solo citan el artículo, ej. "Artículo 89.").

## 2026-11-07 · Cartilla DIAN: Word y Excel aparece en el simulacro por capítulo
QUE SE HIZO: el capítulo «Word y Excel: del nivel básico al medio» no salía en la lista del simulacro por capítulo (sus 52 preguntas solo salían en el general). Ya aparece.
COMO SE HIZO: se agregó su nombre a la lista de bloques (BLOQUES.OFIM) que alimenta el selector del simulacro. Verificación completa de la cartilla DIAN en navegador: 33 capítulos, 530 lecciones, 540 fichas y 1.429 preguntas sin claves inválidas ni opciones repetidas.
QUE FALTA: equilibrar el largo de opciones en 119 preguntas donde la correcta es notoriamente la más larga; ampliar la explicación «Artículo 89.» (recurso por correo electrónico).

## 2026-11-07 · Cartillas DIAN y Procuraduría: opciones equilibradas y quices sin respuestas regaladas
QUE SE HIZO: DIAN: en 76 preguntas la respuesta correcta era notoriamente la opción más larga; se reescribieron las opciones incorrectas para que el largo sea parejo y sigan siendo creíbles (la correcta y su explicación no cambian). Se amplió la explicación «Artículo 89.» (recurso por correo electrónico). Procuraduría: auditoría completa (27 capítulos, 387 lecciones, 819 preguntas de casos, simulacro y quices) y se quitaron de los quices 24 preguntas de concepto cuya descripción ya traía escrita la respuesta.
COMO SE HIZO: script al final de cada cartilla que reemplaza las opciones por texto de pregunta + respuesta correcta (en casos, simulacro y repaso) y filtra el banco del quiz de Procuraduría. Verificado en navegador.
QUE FALTA: Procuraduría: ampliar 293 explicaciones de casos demasiado cortas (USU, COMP, PGN y DISC primero); equilibrar el largo en 381 preguntas de quices generados desde glosario y normas; nota de vigencia (Ley 1952, art. 56) en la prohibición para exservidores de la Ley 1474.

## 2026-11-08 21:15 - sitio.pak y php.pak
QUE SE HIZO: todos los precios de las cartillas suben $5.000 en todos los concursos y niveles (DIAN, Procuraduria, CAR y Docentes): 35/40/45/50 mil pasan a 40/45/50/55 mil. Paquete DIAN + Procuraduria: de $70.000 a $80.000. Se cambiaron 895 paginas (4.099 valores: botones Pagar, "desde $", preguntas frecuentes, terminos, guias, calculadora de pagar.html), el panel y el chat (lib.php, chat_core.php) y el cobro real (acceso/wompi.php, funcion wp_precio; este archivo no se instala desde GitHub: lo subio Claudia a mano a public_html/acceso). No cambian: el curso de Examen de Estado para abogados ($50.000), el Plus (+$20.000) ni gastrobarpossystem.
COMO SE HIZO: la primera version de los paquetes salio sin firma valida (se reutilizo el encabezado anterior) y actualizar.php la rechazo; se volvieron a firmar con HMAC (site/php + clave) y se verifico contra la firma de la version anterior. Sobre los paquetes publicados el 6 de noviembre (nada mas cambio); cada valor se reemplazo una sola vez con +5.000 y se verifico pagina por pagina que el resto del texto quedara identico. wompi.php se tomo de la copia del servidor. El monto que Wompi cobra y el que muestra pagar.html coinciden por concurso y nivel.
QUE FALTA: rehacer piezas con el precio viejo (ebook de Docentes del Drive, imagenes de anuncios y og-*.png con precio); revisar la zona de pagos en la pagina real.

## 2026-11-08 21:40 - sitio.pak y php.pak
QUE SE HIZO: (1) pagar.html: etiqueta Docentes pasa de "82 acuerdos CNSC" a "90 entidades". (2) descargar.php: los enlaces de respaldo de Drive de los 3 ebooks apuntan a los PDFs corregidos (docente v3, procuraduria v3, comportamentales v2) con precio por nivel y WhatsApp 316 698 2472.
COMO SE HIZO: se tomaron los paquetes vigentes, se cambio solo eso y se volvieron a firmar (HMAC verificado); php -l ok.
QUE FALTA: compartir como "cualquier persona con el enlace" los v3 de Docentes y Procuraduria en Drive, y subir los 3 PDFs a ce_data/ebook/ en el servidor. FORMATO-CARTILLA.md y cartilla nueva siguen sin publicar.

## 2026-11-08 22:15 - sitio.pak
QUE SE HIZO: se corrigieron 2.136 precios en los mensajes prellenados de los botones de WhatsApp (712 paginas de cargos y concursos), que seguian con el precio viejo porque el signo $ va codificado como %24. Ahora coinciden con el precio mostrado en cada pagina.
COMO SE HIZO: sitio.pak vigente, una sola pasada 35>40, 40>45, 45>50, 50>55 sobre %24NN.000 (curso abogados excluido); firma HMAC verificada. Auditoria: sin 312 690, sin 82 acuerdos, un solo WhatsApp (316 698 2472) y sin enlaces internos rotos.
QUE FALTA: decidir si se reemplazan los textos "diez preguntas gratis" (home, DIAN, Procuraduria, CAR y guias) por el simulacro gratis de 30 preguntas.

## 2026-11-08 22:25 - sitio.pak
QUE SE HIZO: sitemap.xml con lastmod 2026-11-08 en las 885 direcciones (el contenido de casi todas cambio hoy por los precios nuevos), para que Google vuelva a rastrearlas.
COMO SE HIZO: sitio.pak vigente, solo sitemap.xml; firma HMAC verificada.
QUE FALTA: las paginas de simulacro y capitulo gratis son noindex a proposito (redirigen al registro), por eso no se les tocaron titulos. Pedir indexacion en Search Console de las paginas de Docentes y Procuraduria; decidir el texto de las "diez preguntas gratis".

## Regla de commits (pedida por Claudia el 2026-11-08)
Todo commit y toda entrada de este historial debe llevar: QUE SE HIZO, POR QUE (el motivo), COMO SE HIZO y QUE FALTA. Aplica tambien a la otra IA que edita el repositorio.

## 2026-11-08 — Noticias propias y banner DIAN
QUE SE HIZO: la página de noticias ahora tiene notas propias (DIAN, Procuraduría, CAR, nueva sección Docentes, CNSC); el banner de cuenta regresiva de index y dian pasa a "Hoy se aplica la prueba escrita" y oculta el contador.
POR QUE: crear contenido auténtico y actual; el contador ya había llegado a cero.
COMO SE HIZO: edición de guias/noticias-concursos.html, index.html y dian.html dentro de sitio.pak y firma HMAC.
QUE FALTA: simulacros indexables por concurso y enlaces internos a cargos; reconciliar fechas de docentes.html.

## 2026-11-08 — Noticias como portal de noticias
QUE SE HIZO: guias/noticias-concursos ahora es un portal (portada, noticia principal, tarjetas por concurso, otros medios, fuentes oficiales) y 4 artículos propios en guias/noticias/<slug> con esquema NewsArticle; agregados al sitemap.
POR QUE: contenido auténtico e indexable, con aspecto de página de noticias real.
COMO SE HIZO: generador /tmp/np/build.py sobre sitio.pak con firma HMAC.
QUE FALTA: verificar que las URLs sin .html funcionen en subcarpeta; más artículos con la revisión diaria.

## 2026-11-08 — Receptor temporal de la OPEC publica de SIMO
QUE SE HIZO: se agrega opec-ingest.php (con clave y vencimiento 2026-11-10) para guardar en ce_data/opec la OPEC publica de SIMO.
POR QUE: guardar requisitos de cada cargo (estudio, experiencia, funciones) y no volver a consultar SIMO; base para evaluar hojas de vida.
COMO SE HIZO: php.pak = el publicado + un archivo nuevo, firmado con HMAC; el navegador envia los datos publicos de SIMO por bloques.
QUE FALTA: bajar los bloques, guardarlos en Drive y alimentar el modulo de hoja de vida.

## 2026-11-08 — Menú: CAR pasa a Noticias
QUE SE HIZO: en el menú superior de 900 páginas, el enlace "CAR" (/#car) se cambia por "Noticias" (/guias/noticias-concursos).
POR QUE: CAR ya está dentro del menú Concursos; el espacio se usa para las noticias propias.
COMO SE HIZO: reemplazo exacto del enlace en el encabezado de cada página dentro de sitio.pak, con firma HMAC.
QUE FALTA: nada de este cambio.

## 2026-11-08 — Copia temporal de la OPEC para llevarla al Drive
QUE SE HIZO: el bloque temporal de diagnostico.php (?opec=1) agrega la accion publicar/borrar, que deja un .json.gz con nombre no adivinable para bajar la OPEC publica de SIMO y la borra despues.
POR QUE: el filtro anti-robots del hosting no deja bajar los datos por consola; hace falta un archivo estatico para llevarlos al Drive.
COMO SE HIZO: php.pak publicado con diagnostico.php modificado, firmado con HMAC.
QUE FALTA: bajar el archivo, borrarlo del servidor y subir las ofertas al Drive; quitar el bloque temporal despues del 10 nov.

## 2026-11-09 — Evalúa tu hoja de vida (pago de $10.000 por evaluación)
QUE SE HIZO: página nueva /evalua-hoja-de-vida (subir hoja de vida, código de un solo uso, aceptación obligatoria de privacidad y términos); franja visible en inicio, DIAN, Procuraduría y Docentes; enlace "Hoja de vida" en el menú de 901 páginas; pagar.html muestra el código y el enlace correcto cuando el pago es de este producto (código que empieza por V-). Paquete php: cv.php (analiza con Haiku en dos pasos contra los requisitos exactos de la OPEC), _cv_opec.php (índice de 4.956 cargos de concursos abiertos) y _cv_codigos.php (códigos de una sola evaluación).
POR QUE: ofrecer a los aspirantes una evaluación de su hoja de vida frente a los requisitos reales de cada cargo, cobrada por evaluación (costo de IA cercano a US$0,004).
COMO SE HIZO: sitio.pak y php.pak firmados con HMAC. El código solo se consume si el análisis sale bien. La hoja de vida no se guarda; sí el registro de aceptación. wompi.php (con el producto "cv") y los tres php nuevos los subió Claudia a mano; el servidor no crea archivos nuevos desde GitHub.
QUE FALTA: prueba real con una hoja de vida; competencias solo por funciones y Decreto 815 (los manuales PDF son escaneos); fechas de inscripción por proceso; quitar el bloque temporal OPEC de diagnostico.php antes del 10 nov (los datos en ce_data/opec se conservan).

## 2026-11-09 — Código de supervisión para Evalúa tu hoja de vida
QUE SE HIZO: _cv_codigos.php acepta un código maestro de supervisión que no se consume y permite probar el analizador sin pagar.
POR QUE: Claudia necesita supervisar y probar el servicio de evaluación sin comprar un código cada vez.
COMO SE HIZO: solo se guarda el hash SHA-256 del código en el archivo (no el código); php.pak firmado con HMAC. Siguen vigentes el tope de 300 evaluaciones diarias y la aceptación obligatoria de privacidad y términos.
QUE FALTA: si el código se filtra, generar otro y publicar el hash nuevo.

## 2026-11-09 Evalúa tu hoja de vida: se retira del sitio mientras siguen las pruebas
QUE SE HIZO: se quita el enlace "Hoja de vida" del menú (901 páginas) y la franja "Evalúa tu hoja de vida" de inicio, DIAN, Procuraduría y Docentes; sitio.pak firmado de nuevo.
POR QUE: la evaluación sigue en pruebas (equivalencias estudio-experiencia, manuales, puntaje de antecedentes) y Claudia pidió no mostrarla al público todavía.
COMO SE HIZO: se quitaron del html el enlace y el bloque de la franja; la página /evalua-hoja-de-vida, cv.php y el pago siguen instalados para pruebas con el código de supervisión; pagar.html conserva el retorno del código V- para quien ya pague.
QUE FALTA: terminar pruebas y volver a mostrar enlace y franjas; texto de manuales por entidad; puntaje de valoración de antecedentes; quitar el bloque temporal OPEC de diagnostico.php antes del 10 nov.

## 2026-11-09 Noticia Docentes: inscripción de vacantes de discapacidad desde el 23 de noviembre
QUE SE HIZO: se actualiza la noticia de Docentes (mismo enlace) y su tarjeta en el portal de noticias: la CNSC, con la Resolución 11673 del 6 de noviembre de 2026, fijó el inicio de la inscripción de las 2.255 vacantes reservadas a personas con discapacidad (89 entidades, procesos 2917 a 3006) el 23 de noviembre de 2026; la inscripción general sigue como proyección 2027.
POR QUE: la nota anterior hablaba solo de fechas proyectadas y quedó vieja; Claudia pidió revisar la información de Docentes y sacar la noticia, con datos nuevos y de fuente oficial.
COMO SE HIZO: edición de guias/noticia-concurso-docente-2026-28000-vacantes.html y guias/noticias-concursos.html dentro de sitio.pak (firma HMAC); fuente: aviso de la CNSC del 6 de noviembre de 2026. No se usó la competencia como fuente.
QUE FALTA: confirmar la fecha de cierre de esta inscripción en el aviso de la CNSC (no pude abrir la página oficial desde aquí) y agregarla; publicar la noticia de inscripción general cuando haya fecha oficial.

## 2026-11-09 Noticia Docentes: fecha de cierre confirmada
QUE SE HIZO: la noticia de Docentes y su tarjeta en el portal indican que la inscripción de las vacantes reservadas a personas con discapacidad va del 23 de noviembre de 2026 al 15 de enero de 2027 (se quita la nota que pedía confirmar el cierre).
POR QUE: Claudia verificó en la página oficial de la CNSC (cnsc.gov.co) el banner con esas fechas.
COMO SE HIZO: edición de guias/noticia-concurso-docente-2026-28000-vacantes.html y guias/noticias-concursos.html dentro de sitio.pak firmado con HMAC.
QUE FALTA: publicar la noticia de inscripción general cuando haya fecha oficial.

## 9 nov 2026, 11:40 - sitio.pak (buscador de cargos)
- El buscador de cargos (inicio, /dian y /procuraduria) ahora encuentra por número de convocatoria: "01-2026", "1-2026", "234-2026" o "Convocatoria 01 - 2026" (también con "empleo" o "N.º" delante). Sale la cartilla del cargo al que pertenece ese empleo (ej. 01-2026 = Asesor 1AS-19 · Disciplinario; 234-2026 = Sustanciador 4SU-11). Solo Procuraduría. El texto de ayuda del buscador incluye el ejemplo 234-2026.

## 9 nov 2026, 11:55 - sitio.pak (buscador de /pagar)
- El buscador de cargo de la página de pago (/pagar) también encuentra por número de convocatoria: "01-2026", "234-2026", "Convocatoria 01 - 2026". Coincidencia exacta con el Empleo (1 no trae 10 ni 11). El texto del campo ahora dice "Cargo, código, N.º de empleo o convocatoria (01-2026)".

## 9 nov 2026, 12:20 - sitio.pak (todos los buscadores de cargo)
- Los buscadores de cargo del inicio, /dian, /procuraduria, CAR, Docentes y /pagar ahora aceptan casi cualquier forma de escribir: "1as19", "1AS-19", "1as 19", "asesor grado 19", "sustanciador 4su11", "01-2026", "01 de 2026", "convocatoria 234", "empleo 1", "N.º 234" y "OPEC 263296". Se ignoran palabras de relleno (convocatoria, empleo, grado, nivel, de, del...), se separa por guiones y puntos, y se compara también sin separadores. Convocatoria/empleo con número usa coincidencia exacta (1 no trae 10 ni 11). En el inicio, "OPEC 263296" ahora funciona igual que "263296".
- No cambia: el selector dentro de la cartilla cifrada ni los bots de chat/WhatsApp.

## 9 nov 2026, 17:00 - sitio.pak (enlace de Facebook en el encabezado)
QUE SE HIZO: se agregó un botón con el logo de Facebook (azul) en el encabezado, entre el menú ("Preguntas") y el botón de modo claro/oscuro, que abre https://www.facebook.com/concursosdelestado/ en otra pestaña. Está en las 901 páginas que tienen ese encabezado. En celular se oculta junto con el botón de la luna, como ya hacía el encabezado.
POR QUE: Claudia pidió incorporar el enlace de la página de Facebook al sitio, arriba y no en el pie de página.
COMO SE HIZO: se insertó un enlace con las clases "thm cefb" (mismo estilo del botón de la luna) justo antes del botón #thm en cada página, dentro de sitio.pak firmado con HMAC. Solo cambian esas 901 páginas.
QUE FALTA: publicar cuando Claudia diga "publica". Si quiere el enlace también en celular, hay que dejarlo visible en la regla móvil del encabezado.

## 9 nov 2026, 17:30 - sitio.pak (SEO: convocatoria en las páginas de cargos de Procuraduría)
QUE SE HIZO: en las 380 páginas de cargos de Procuraduría (/cargos/procuraduria/...) se agregó el número de convocatoria (ej. "Convocatoria No. 57-2026") en la primera línea visible bajo el título y en la meta descripción y og:description (hasta 3 convocatorias en la descripción, todas en el texto de la página).
POR QUE: Search Console muestra que casi todo el tráfico es DIAN y que los clientes buscan por número de convocatoria; las páginas de Procuraduría no lo mencionaban.
COMO SE HIZO: el número sale del campo de empleos de cada cargo en el buscador (Empleo N = Convocatoria N-2026, verificado con la convocatoria oficial No. 01-2026). Solo cambian esas 380 páginas dentro de sitio.pak firmado con HMAC.
QUE FALTA: lo mismo para DIAN no aplica (el concurso ya se presentó); revisar en Search Console las 31 páginas con noindex.

## 9 nov 2026, 19:55 - embudo de ventas del admin (limpieza de datos, sin cambio de código)
QUE SE HIZO: se vació el embudo de ventas (Admin > Ventas > Embudo): de 213 contactos se borraron 127 que no habían cerrado (95 Nuevo contacto, 20 Consulta, 11 Precio enviado, 1 Esperando pago). Se conservaron los 86 de "Código entregado". No cambió ningún archivo del sitio ni del servidor: no hay sitio.pak ni php.pak nuevos.
POR QUE: Claudia quería empezar de cero con el embudo; la mayoría eran contactos estancados de hace 10 a 20 días y con el precio viejo ($35.000). Se conservaron los clientes para no perder el historial de ventas ni las estadísticas (cierre y vendido del mes). Los códigos de acceso (accesos_admin) no se tocaron.
COMO SE HIZO: con la sesión de administradora, se llamó a la API del admin (crm_lista y luego crm_borrar, uno por uno, sobre las etapas distintas de "activo"). Antes se descargó el respaldo completo en JSON (respaldo-embudo-2026-11-09.json, en Descargas de Claudia y una copia en el localStorage del navegador del admin). Verificado después con crm_lista: 86 contactos, todos en "activo".
QUE FALTA (para la IA que edita cartilla.enc, donde vive la pantalla del embudo): quitar las barras de desplazamiento de cada columna del tablero y hacerlo más dinámico. (1) Las columnas crecen con su contenido, sin scroll interno. (2) Cada columna muestra solo las 5 tarjetas con seguimiento más urgente y un botón "ver todas". (3) Indicadores y Comprobante aparecen solo cuando tienen contactos. (4) Mover una tarjeta de etapa con un solo toque y actualizar al instante el contador de cada etapa. Publicar solo cuando Claudia diga "publica".

## 10 nov 2026 - sitio.pak (celular: menú inferior al alcance del pulgar y normas de accesibilidad móvil)
QUE SE HIZO: en las 901 páginas del sitio, en pantallas de hasta 640 px, se agregó una barra fija inferior con 5 botones: Inicio, Mi cargo, botón central amarillo, Mi cartilla y Más. El botón central es "Simulacro" (lleva al simulacro gratis del concurso de esa página) y en las páginas de cargo pasa a "Activar" (abre el pago, o WhatsApp si el pago aún no está habilitado). "Más" abre el menú lateral de siempre. Se oculta al escribir en un campo para no tapar el teclado. Se agregó el enlace "Saltar al contenido" (con id en <main>), objetivos táctiles de 44 px (botones, enlaces del pie, resúmenes de preguntas frecuentes, casillas 24 px), campos de 16 px (evita el zoom automático de iOS) y letra mínima de 12,5 px en etiquetas.
POR QUE: Claudia pidió mejorar la parte móvil según normas internacionales (WCAG 2.2, Apple HIG y Material: objetivos de 44-48 px, navegación inferior al alcance del pulgar).
COMO SE HIZO: bloque <style id="ce-mbnav-css">, <nav id="mbnav"> y <script id="ce-mbnav-js"> insertados antes de </body> en cada página. En móvil se ocultan el botón "Cuenta gratis" y el menú hamburguesa del encabezado, el botón flotante de WhatsApp y la barra .dock de las páginas de cargo (sus funciones quedan en la barra inferior). El botón de compartir y el aviso de cookies suben para no quedar tapados. El aviso de cookies conserva el texto legal completo (Meta y Google) y es más compacto. Medido con Chrome a 360 px: sin desborde horizontal en las páginas de prueba y objetivos pequeños bajaron de unos 41 a unos 3.
QUE FALTA: pagar.html y las guías de simulacro sin encabezado no llevan la barra. WhatsApp quedó dentro de "Más" (menú lateral). Probar en un celular real y revisar el contraste del botón compartir sobre texto.

## 10 nov 2026 - sitio.pak (celular: los enlaces abren en la misma pestaña)
QUE SE HIZO: en pantallas de hasta 640 px, los enlaces que abrían pestaña nueva (WhatsApp, Facebook, términos, privacidad, CNSC, menú de compartir) ahora abren en la misma pestaña. En computador no cambia.
POR QUE: Claudia pidió que en modo celular no se abran pestañas diferentes porque no hay necesidad.
COMO SE HIZO: script <script id="ce-mbself"> en las 901 páginas, después del script del menú inferior: al tocar un enlace con target="_blank" y pantalla <= 640 px, cambia el target a _self (escucha en captura, cubre enlaces creados después). Probado con Chrome: móvil misma pestaña, escritorio pestaña nueva.
QUE FALTA: si alguien no tiene WhatsApp instalado, saldrá del sitio hacia la página de WhatsApp.

## 10 nov 2026 - php.pak (diagnostico.php: se quita el receptor temporal de OPEC)
QUE SE HIZO: se eliminó de diagnostico.php el bloque temporal que recibía la OPEC pública de SIMO (se activaba con ?opec=1). El resto de la página de diagnóstico de correo y ebook queda igual.
POR QUE: el bloque vencía el 10 de nov de 2026 y ya cumplió su función; dejarlo era código abierto sin uso.
COMO SE HIZO: se borraron las 38 líneas del bloque (líneas 2 a 39), se verificó sintaxis con php -l y se reconstruyó php.pak firmado (CP1); los otros 18 archivos no cambiaron.
QUE FALTA: borrar a mano en el hosting, si existen, la carpeta ce_data/opec/ y el archivo opec-*.json.gz de la raíz (el servidor solo actualiza archivos existentes y no los borra).

## 10 nov 2026 - sitio.pak (noticias: DIAN post-prueba, enlace a Noticias en la portada y en el menú del celular)
QUE SE HIZO: (1) la noticia de la DIAN pasa de "hoy se aplica la prueba escrita" a "ya se presentó la prueba escrita, ahora vienen los resultados" (artículo, tarjeta principal de /guias/noticias-concursos, metadatos, fecha 10 nov y sitemap; se mantiene la URL ...-8-noviembre). (2) El aviso de la portada y de /dian dice "Ya se presentó la prueba escrita del concurso DIAN 2676" y conserva el enlace a Noticias. (3) Se agrega "Noticias" al menú lateral del celular (Más > Sitio) en las 901 páginas.
POR QUE: la portada seguía diciendo "Hoy se aplica" y el enlace a Noticias no se veía: el script de cuenta regresiva reescribía el texto del aviso al llegar la fecha y borraba el enlace; el enlace del menú superior se oculta bajo 1340 px y el menú del celular no lo tenía.
COMO SE HIZO: reemplazos exactos de texto; se quitó del script del aviso la línea que reescribía el título y el texto; ancla nueva en el menú lateral (ce-mnav-js). Verificado con Chrome a 360 y 1200 px; auditoría: menú superior, lateral y barra inferior idénticos en las 901 páginas.
QUE FALTA: el enlace Noticias del menú superior sigue oculto bajo 1340 px (decidir si se reubica); actualizar la noticia de Procuraduría el 11 nov con la decisión sobre reclamaciones; pagar.html sin barra inferior.

## 10 nov 2026 - cartilla.enc (precios del panel de administración: +$5.000 y Abogados $99.000)
QUE SE HIZO: en el panel de administración de la cartilla se actualizaron 92 precios de los mensajes de venta, las respuestas del bot, los guiones y la tabla de precios del embudo (NIVP/PRECIO) al esquema +$5.000 (DIAN y CAR: $40.000, $45.000, $50.000; Procuraduría: hasta $55.000 asesor y ejecutivo; Docente: $40.000, $45.000, $50.000, $55.000; "desde $40.000"; combo "ambos" $80.000; precio por defecto del cuadro financiero $45.000). Abogados · Examen de Estado pasa a $99.000 en todos sus listados.
POR QUE: Claudia encontró precios viejos dentro de la cartilla; el servidor ya cobraba con +$5.000 desde el 9 de nov pero estos textos seguían con los valores anteriores. Abogados se cobrará a $99.000 por decisión de Claudia.
COMO SE HIZO: se descifró la cartilla.enc publicada (commit 87e562c), se cambiaron solo los textos de precio en la región del administrador y se volvió a cifrar y firmar (CE1); se verificó que lo demás es idéntico byte por byte y que no queda ningún $35.000 en esos mensajes.
QUE FALTA: los mensajes dicen "simulacro gratis de 30 preguntas" y el de DIAN ya es de 50; si Abogados se vende con Wompi, el valor del producto en wompi.php (que se sube a mano) debe cambiarse a 99000.

## 10 nov 2026 - php.pak (Abogados $99.000 en el embudo)
QUE SE HIZO: en acceso/lib.php el precio de 'abog' en crm_precio pasa de 50000 a 99000; los otros 18 archivos no cambian.
POR QUE: el curso de Abogados se cobrará a $99.000 y el embudo debe sugerir ese valor.
COMO SE HIZO: se reconstruyó php.pak firmado (CP1) a partir del publicado, con ese único cambio.
QUE FALTA: nada de este cambio.

## 10 nov 2026 - sitio.pak (celular sin desbordes, Abogados $99.000 y hoja de vida oculta)
QUE SE HIZO: (1) en 913 páginas se agrega un bloque de estilos para celular (id ce-mob2): el texto largo ya no ensancha la página, las tablas llevan su propio desplazamiento, casillas de 24 px con zona táctil de 44 px, enlaces del pie tocables, letras de 13 px como mínimo y aviso de cookies más compacto; se corrige el desborde de pagar.html a 320-360 px y de procuraduria.html a 320 px. (2) La página del curso de Abogados cambia de $50.000 a $99.000 (6 menciones). (3) /evalua-hoja-de-vida pasa a noindex,nofollow y sale del sitemap.
POR QUE: pagar.html y procuraduria.html se desbordaban de lado en celulares angostos; Claudia pidió el precio de Abogados en $99.000 y que "Evalúa tu hoja de vida" siga escondida (seguía con index,follow y en el sitemap).
COMO SE HIZO: se partió del sitio.pak publicado (commit 87e562c), se revisaron 66 páginas de todas las carpetas a 320, 360 y 390 px y se reconstruyó sitio.pak firmado (CS1).
QUE FALTA: evalua-hoja-de-vida.html (oculta, en pruebas) todavía sobra 21 px a 320 px por el campo de subir archivo; pagar.html sigue sin barra inferior; quedan 3 frases en "usted" en la portada y el método.

## 10 nov 2026 - sitio.pak (Docentes: pestañas de la página con el texto cortado)
QUE SE HIZO: en concursos/docentes.html las 9 pestañas (Resumen, Vacantes, Fases, Ponderación, Ley 2418, Requisitos, Antecedentes, Entrevista, Tips) ya no se cortan: la rejilla .dp-tabs pasa de filas fijas de 56 px a filas automáticas y cada botón ocupa el alto de su fila.
POR QUE: Claudia vio que el subtítulo ("Lo esencial", "Paso a paso"…) quedaba tapado por la fila siguiente; las filas fijas de 56 px eran de la versión anterior y los botones actuales llevan subtítulo y la marca "Estás aquí" (hasta 114 px).
COMO SE HIZO: bloque de estilos id ce-dptabs al final del head de esa página; se verificó a 1327 y 390 px (ningún botón con texto cortado ni desborde) y se reconstruyó sitio.pak firmado (CS1) a partir del publicado en el commit anterior.
QUE FALTA: nada de este cambio; el error ya estaba publicado antes de los cambios de celular de hoy, no vino de ellos.

## 10 nov 2026 - sitio.pak (Docentes: fechas confirmadas por la CNSC y enlace al simulador oficial)
QUE SE HIZO: (1) en concursos/docentes.html y concursos/docentes-fechas.html la inscripción de las vacantes reservadas a personas con discapacidad pasa de "tercera semana de noviembre y diciembre" a "del 23 de noviembre de 2026 al 15 de enero de 2027" (Resolución 11673 del 6 de noviembre de 2026), en la fase Inscripciones, el cronograma, la lista de inscripciones y las preguntas frecuentes (incluido el dato estructurado). (2) Aviso "Fecha confirmada por la CNSC" arriba de las pestañas y del cronograma. (3) Cuadro en la pestaña Ley 2418 con las fechas, la gratuidad con certificado y las jornadas de acompañamiento por el sismo del 10 de agosto de 2026. (4) Cuadro "Simulador oficial de la CNSC" (publicado el 9 de noviembre) con enlace, aclarando que es orientativo, y recordando lo nuestro: la pestaña Ponderación y el simulacro gratis de 30 preguntas. (5) "Actualizado" de la página de fechas y lastmod del sitemap pasan al 10 de noviembre.
POR QUE: Claudia pidió revisar la página de la CNSC y mejorar Docentes con lo nuevo: la Resolución 11673 fijó las fechas que estaban como preliminares y la CNSC lanzó un simulador oficial de empleos, antecedentes y escalafón que conviene enlazar en vez de competir con él.
COMO SE HIZO: se revisó la página de la CNSC en el navegador (avisos, normatividad y las 5 pestañas del simulador); se partió del sitio.pak publicado (commit 6b98a3d), se cambiaron solo esos dos archivos y el sitemap con reemplazos exactos verificados, se revisó a 1280 y 390 px (sin desborde) y se reconstruyó sitio.pak firmado (CS1).
QUE FALTA: las inscripciones sin reserva (febrero de 2027) y las pruebas (octubre de 2027) siguen preliminares: actualizar cuando la CNSC publique el acuerdo con fechas. No se tocó el resto del sitio.

## 10 nov 2026 - cartilla.enc (precios viejos en las páginas gratis del panel)
QUE SE HIZO: en las 5 páginas gratis que se sirven dentro del panel (Curso: derecho de petición y los simulacros gratis de DIAN, Procuraduría, CAR y Docentes) se cambian 12 textos de precio de $35.000 a $40.000: "desde $35.000 según tu cargo" (aviso de pago en línea), "Pago único desde $35.000 según tu nivel" y el cuadro "¿Quieres la cartilla de tu cargo?" (DIAN cuesta, Procuraduría desde, CAR desde).
POR QUE: Claudia vio en el celular, dentro del curso de derecho de petición, el cuadro con $35.000 cuando el precio desde el 9 de noviembre es $40.000. La corrección anterior de cartilla.enc solo cubrió los mensajes del administrador; estas páginas viven en bloques aparte (x-fp) dentro de la cartilla.
COMO SE HIZO: se descifró la cartilla publicada (commit anterior), se decodificó cada bloque fp-*, se reemplazó $35.000 solo donde el contexto era de precio (comprobado con una regla que falla si no lo es) y se volvió a codificar; se re-cifró cartilla.enc y se verificó firma, descifrado idéntico y que todo lo que está fuera de esos bloques es idéntico byte a byte.
QUE FALTA: el cuadro dice "DIAN cuesta $40.000" aunque DIAN va de $40.000 a $50.000 según el nivel; conviene cambiarlo a "desde $40.000" en una próxima revisión de textos.

## 10 nov 2026 - sitio.pak (Docentes en celular: al tocar una pestaña el contenido ahora queda a la vista)
QUE SE HIZO: en concursos/docentes.html la función que cambia de pestaña (show) ahora, en pantallas de hasta 900 px, lleva la pantalla al comienzo del contenido de la pestaña elegida, justo debajo del encabezado fijo. En computador no cambia nada.
POR QUE: Claudia vio en el celular que al tocar una de las 9 pestañas la página la mandaba hacia arriba en vez de hacia abajo, donde está el contenido. La función llevaba la pantalla al comienzo de todo el bloque (aviso, guía y pestañas), que en el celular es muy alto, y el contenido queda mucho más abajo.
COMO SE HIZO: se partió del sitio.pak publicado, se cambió esa línea con un reemplazo exacto y se probó con navegador a 390 px: antes, el contenido de la pestaña quedaba fuera de la pantalla; ahora queda a 73 px del borde de arriba (justo bajo el encabezado) tanto con "Ponderación" como con "Tips"; los botones "Siguiente" y "Anterior" usan la misma función. Se reconstruyó sitio.pak firmado (CS1).
QUE FALTA: probar en un celular real (Android y iPhone); en computador el contenido de la pestaña queda cerca del borde de abajo de la pantalla, se puede subir en otra revisión.

## 10 nov 2026 - sitio.pak (Docentes en computador: al tocar una pestaña se ve su contenido)
QUE SE HIZO: en concursos/docentes.html la función de cambio de pestaña (show) ahora lleva la pantalla al comienzo del contenido de la pestaña elegida, bajo el encabezado fijo, también en computador (antes solo en celular).
POR QUE: Claudia vio que en computador pasaba lo mismo que en celular: al tocar una pestaña la página la mandaba hacia arriba, al aviso y la guía, y el contenido quedaba casi fuera de la pantalla.
COMO SE HIZO: se partió del sitio.pak publicado (commit 2fb06d0) y se quitó la condición de ancho de pantalla de esa función con un reemplazo exacto. Se probó con navegador a 1280 y 390 px: el contenido de la pestaña queda a unos 73 a 78 px del borde de arriba, justo bajo el encabezado. Se reconstruyó sitio.pak firmado (CS1).
QUE FALTA: al saltar al contenido las pestañas quedan arriba; se navega con "Anterior" y "Siguiente" del final de cada tema o subiendo. Si se prefiere ver siempre las pestañas, hacerlas pegajosas (sticky).

## 10 nov 2026 - sitio.pak (noticias: Docentes, DIAN y CAR con datos oficiales de la CNSC)
QUE SE HIZO: (1) Docentes: en la noticia del concurso se agregó "El tamaño del concurso": 31.163 vacantes en 89 entidades territoriales certificadas. (2) DIAN: en la noticia de la prueba escrita del 8 de noviembre se agregaron 218.051 citados, 300 instituciones, 51 ciudades y cerca de 2.700 aspirantes con discapacidad con ajustes razonables. (3) CAR: la noticia y su tarjeta dejan de decir "aplazadas hasta el 31 de diciembre" y pasan a decir que la compra de derechos y las inscripciones siguen aplazadas mientras rigen las medidas del Decreto Legislativo 1384 de 2026 (Resolución 10567 del 16 de septiembre de 2026); oferta oficial de 1.383 empleos y 1.832 vacantes, con la CDMB incorporada. La dirección de la noticia no cambió.
POR QUE: Claudia pidió revisar las noticias de los concursos (DIAN, Procuraduría, Docentes y CAR) con fuentes oficiales. La CNSC no fija el 31 de diciembre como fecha de inscripción; condiciona el aplazamiento al levantamiento de las medidas del sismo.
COMO SE HIZO: solo cnsc.gov.co como fuente (no se usó competencia); se partió del sitio.pak publicado, se cambiaron 4 archivos con reemplazos exactos y se reconstruyó sitio.pak firmado (CS1); se verificó firma y que solo esos 4 archivos difieren (973 entradas).
QUE FALTA: Procuraduría: no hubo dato oficial nuevo; revisar el 11 de nov por la decisión de reclamaciones. CAR: actualizar cuando la CNSC publique nueva fecha de inscripciones. Resultados de Valoración de Antecedentes de EON y CORPOMOJANA (12 de nov).

## 10 nov 2026 - sitio.pak (CAR: se corrige la noticia, Corponor sí informó el 31 de diciembre)
QUE SE HIZO: la noticia de CAR y su tarjeta vuelven a mencionar el 31 de diciembre de 2026, atribuido a Corponor (16 de octubre), junto con la Resolución 10567 de la CNSC y el Decreto Legislativo 1384; se aclara que la CNSC aún no anuncia la nueva fecha de inscripciones. Cifra: 1.832 vacantes en 33 corporaciones.
POR QUE: en el cambio anterior se dijo que la CNSC no fijaba el 31 de diciembre; Corponor, entidad oficial, sí lo publicó, así que había que presentar ambas fuentes.
COMO SE HIZO: reemplazos exactos sobre el sitio.pak publicado, firma verificada.
QUE FALTA: no se halló noticia de CAR fechada hoy; revisar mañana.

## 10 nov 2026 - sitio.pak (CAR: fecha de la noticia)
QUE SE HIZO: la tarjeta y la noticia de CAR pasan de "8 de noviembre" a "10 de noviembre de 2026" (fecha visible, datePublished/dateModified y lastmod del sitemap).
POR QUE: Claudia vio que la tarjeta seguía con la fecha vieja aunque el contenido se actualizó el 10.
COMO SE HIZO: reemplazos exactos sobre el sitio.pak publicado; firma verificada.
QUE FALTA: la portada mostraba aún el texto anterior de la tarjeta; debería actualizarse sola al llegar este pak (~10 min); si no, revisar de dónde lee la portada.

## 10 nov 2026 - sitio.pak (página de noticias con formato de portada de medio)
QUE SE HIZO: guias/noticias-concursos.html: cada noticia lleva una ilustración (degradado con los colores de la entidad y la palabra del concurso en grande); la noticia principal queda junto al bloque "Para no perderte" (4 enlaces); banner "Estudia lo que te toca a tu cargo" (cartillas interactivas, simulacro gratis de 30 preguntas) arriba y abajo de "Últimas noticias". No se mencionó el tutor con IA.
POR QUE: Claudia pidió que las noticias se vean como la portada de TBN. Se aprobó la maqueta y dijo "publica".
COMO SE HIZO: se partió del sitio.pak publicado; se añadió un bloque de estilos nuevo (npcss2) y marcas HTML con reemplazos exactos; se probó a 1280 y 390 px sin desborde; pak firmado (CS1); solo cambió ese archivo.
QUE FALTA: las ilustraciones son provisionales (degradados); las propias de cada noticia se crean al publicar cada noticia nueva. Las páginas de cada noticia (guias/noticia-*.html) aún no llevan ilustración.

## 10 nov 2026 - sitio.pak (textos de la página en tuteo: Docentes, inicio, DIAN, Procuraduría y CAR)
QUE SE HIZO: se cambiaron a tuteo 52 apariciones de 23 frases distintas con "usted" en 7 páginas públicas (index, procuraduria, dian, concursos/docentes, concursos/corporaciones-autonomas-regionales, guias/estudiar-por-cargo, guias/index). Ejemplos: "Consulte su cargo y verifique su cartilla" pasa a "Consulta tu cargo y verifica tu cartilla"; "Seleccione cada etapa" a "Selecciona cada etapa"; "Elija su concurso y busque su cargo" a "Elige tu concurso y busca tu cargo"; "Ajustada a su empleo" a "Ajustada a tu empleo"; en el simulacro de Docentes, "La cartilla completa le permite..." a "te permite...".
POR QUE: la regla es tuteo en todo el marketing, y en la revisión del sitio quedaban estas frases pendientes (CAMBIOS.md anterior, "QUE FALTA").
COMO SE HIZO: reemplazos de frases exactas, partiendo del sitio.pak publicado más reciente (commit de80187, que incluye los cambios de noticias de la otra sesión); se comprobó que solo cambian esos 7 archivos, que el número de etiquetas div no varía y que ya no queda ninguna de las frases viejas; se reconstruyó sitio.pak firmado (CS1).
QUE FALTA: no se tocaron las funciones citadas del Manual (por ejemplo "personal a su cargo"), que son texto oficial, ni la política de privacidad (documento legal en tono formal), ni las páginas de cada cargo (carpeta cargos), que tienen su propio texto. Si se quiere tuteo también en la política de privacidad, decidirlo aparte.

## 11 nov 2026 — Términos: vigencia de cada pago y de la promoción
- Términos de uso (terminos.html): se aclara el "desde" y el "hasta" del acceso de cada pago (desde que se confirma el pago o se activa el código hasta 30 días después de la prueba escrita; la fecha exacta sigue en "Vigencia" de la cuenta).
- Nueva cláusula en la sección 7: los valores publicados son de promoción y rigen hasta el 20 de noviembre de 2026, inclusive; los pagos aprobados en ese plazo conservan valor y vigencia; después los valores pueden cambiar. Fecha de actualización: 11 de noviembre de 2026.
- Qué falta: si el 20 de noviembre se mantiene o cambia el precio, actualizar esta cláusula, las páginas con precios y pagar.html. Para volver atrás: revertir este commit.

## 12 nov 2026 — Email marketing: subir imagen y programar envíos
- Subir imagen: en el formulario de Email marketing hay un campo «Subir imagen» (JPG o PNG). El navegador la reduce a máximo 1.200 px de ancho; el servidor valida que sea una imagen real (máximo 1,5 MB, 60 imágenes) y la guarda en ce_data/imagenes (no se borra al actualizar el sitio). Aparece en el desplegable «Imagen del correo» como «📤 nombre» y se ve en la vista previa y en el envío. Se sirve por acceso/api.php?a=imgc&f=up-<16 hex>.png|jpg.
- Programar envío: nuevo campo «Programar envío para (hora de Colombia)», botón «⏰ Programar envío a N» y botón «📅 Programados» (ver avance y cancelar). El servidor guarda el envío en ce_data/programados.json y lo manda por tandas de 40 en cada revisión, respetando bajas, mercadeo (si es comercial), límite diario y el horario de la Ley 2300 (un comercial fuera de horario se rechaza al programar y no sale hasta que esté en horario). Si el correo falla 3 veces seguidas el envío se detiene con estado «error».
- Quién revisa los envíos (sin crear nada): (1) la tarea cron que ya existe y corre acceso/actualizar.php: al terminar, lib.php corre los envíos vencidos (deja una línea «Programados» en ce_data/update.log); (2) respaldo por visitas: si hay un envío vencido y la última revisión fue hace más de 4 minutos, una visita al sitio lo corre después de responder; (3) opcional, más puntual: una tarea cron cada 5 minutos con curl a acceso/api.php?a=prog&t=TOKEN (el TOKEN y la línea se ven en «Programados»).
- Importante para quien mantenga esto: actualizar.php solo instala los archivos PHP de una lista fija (suscribir, baja, confirmar, descargar, diagnostico, prueba-correo, _suscripcion, _correo, acceso/api|lib|chat|chat_core|whatsapp|index, admin/index). Por eso NO se crearon archivos nuevos: todo vive en acceso/lib.php y acceso/api.php.
- Archivos: acceso/lib.php (cm_img_ok, cm_img_subir, cm_prog_*, 4 operaciones nuevas, ganchos), acceso/api.php (operaciones, rutas a=imgc y a=prog, out() capturable, gancho de visita) y cartilla.enc (formulario).
- Qué falta: probar un envío programado real a info@concursosdelestado.com; editar un envío ya programado (hoy solo se cancela y se vuelve a crear).
- Para volver atrás: revertir este commit.

## 12 nov 2026 — SEO de los 380 cargos de Procuraduría: títulos, descripciones y enlaces entre cargos
- QUE SE HIZO: en las 380 páginas de cargos/procuraduria/ (excepto el índice) se unificó el título, la descripción (meta y Open Graph) y se agregó el bloque «Cartillas de cargos parecidos» (hasta 6 enlaces) dentro de «Sigue estudiando».
- POR QUE: Search Console (16 oct–10 nov) mostró que casi todo el tráfico es de DIAN, concurso que ya se presentó (8 nov), y que la mayoría de las 207 páginas sin indexar son «Descubierta: actualmente sin indexar» (165): Google las conoce pero no las rastrea. Los títulos de Procuraduría tenían tres formatos distintos y 126 pasaban de 70 caracteres, a veces cortados a mitad de palabra («Donde se», «Relatoría»); 282 descripciones pasaban de 160.
- COMO SE HIZO: título «{Cargo} {CÓDIGO} Procuraduría · Conv. {n}» (la convocatoria hace único cada título; si aun así se repite se agrega la dependencia). Descripción de máximo 160 caracteres con cargo, código, convocatoria, ejes y lecciones y «Prueba 10 preguntas gratis». Enlaces entre cargos: primero hasta 4 del mismo cargo (otras dependencias) y luego del mismo tipo de empleo, repartidos para que casi todas reciban enlaces entrantes (379 de 380). Script: /tmp/cce/seo/seo2.py (no queda en el repo).
- QUE FALTA: pedir en Search Console la indexación de las páginas más importantes; revisar en 2 a 4 semanas si baja el número de «Descubierta: sin indexar»; decidir si las guías de simulacro (hoy noindex a propósito) pueden indexarse; marcar DIAN como «concurso presentado». Para volver atrás: revertir este commit.

## 12 nov 2026 · Portada centrada en Procuraduría
**QUE SE HIZO:** La portada dejó de girar alrededor de DIAN. Se quitó la franja "Ya se presentó DIAN 2676" y se puso una de Procuraduría (fechas 17, 20, 27 y 30 de nov). Se agregó la sección #procuraduria con los 4 niveles y precios. Se reordenó el orden de los concursos (Procuraduría, CAR, Docentes, DIAN) en título, descripción, buscador, cifras y textos. El ejemplo del tutorial usa cargos de Procuraduría.
**POR QUE:** La prueba de DIAN fue el 8 de nov y la demanda ahora está en Procuraduría.
**COMO SE HIZO:** Edición de index.html dentro de sitio.pak (script /tmp/cce/home).
**QUE FALTA:** Revisar las páginas internas con textos de DIAN (guías, /concursos) y el contenido que sale en el buscador por defecto.

## 12 nov 2026 · Portada: marca en el título y menú
**QUE SE HIZO:** El título de la portada ahora empieza con "Concursos del Estado:" (también og:title). El menú "Guías" lleva a /guias/ (página real) en vez del ancla. En el desplegable de Concursos, DIAN pasó al final de los que tienen cartilla.
**POR QUE:** Ayudar a que Google muestre subpáginas (enlaces de sitio) al buscar la marca, y que DIAN no sea lo primero.
**COMO SE HIZO:** Edición de index.html en sitio.pak.
**QUE FALTA:** Los enlaces de sitio los decide Google; pueden tardar semanas. Más búsquedas del nombre de la marca ayudan.

## 13 nov 2026 - cartilla.enc (copias comprimidas al día en todos los concursos, 63 preguntas por función en Docentes y 3 textos)
QUE SE HIZO: (1) Se regeneraron las seis copias comprimidas (br-dian, br-pgn, br-car, br-doc, br-dcar, br-ddoc) a partir de su fuente y se corrigió el marcador CE-PUB (decía 23278004; la posición real era 33218287; ahora 33283598). (2) Docentes: 63 preguntas nuevas, una por cada función del manual (Res. MEN 3842 de 2022) que no tenía práctica: fun-aula 20, esp-fpre 1, esp-fare 1, fun-ori 9, esp-frec 19, esp-fcoo 13. Casos con enunciado largo, 3 opciones de largo parejo, respuesta repartida (22/20/21), explicación con la función citada al pie de la letra y etiqueta «Nuevo»; van al final de cada capítulo. Total de preguntas: 908 a 971. (3) Motor de Docentes: «Tu avance se guarda en tu cuenta», fecha de inscripción de la Resolución 11673 (23 nov 2026 a 15 ene 2027, vacantes reservadas a discapacidad) y se quitó la mención al módulo «Aptitudes», que no existe.
POR QUE: Claudia pidió un análisis completo de Docentes frente a Procuraduría y completar según los manuales de funciones. Al revisar se encontró que el servidor entrega a los clientes (no a la administradora) la copia Brotli de cada módulo y esas copias estaban sin regenerar desde cerca del 4 de noviembre: a los clientes de Docentes no les llegaban los capítulos etica, psico y evaprend, las 30 preguntas de matemáticas, los videos ni las figuras; a DIAN y Procuraduría no les llegaban las correcciones del 7 de noviembre. Aprobó con «publica».
COMO SE HIZO: git pull, se descifró el cartilla.enc publicado (commit 06b46f3) y se comprobó que era la base; DOCDATA se reserializó con comprobación de ida y vuelta; las funciones se tomaron del texto de la resolución (Drive, carpeta CONCURSO DOCENTE); cada copia Brotli se verificó descomprimiéndola contra su fuente; prueba en Chrome a 400 px con rector, coordinador, orientador, matemáticas y preescolar, sin errores ni desbordes.
QUE FALTA: REGLA PARA TODA EDICION DE cartilla.enc: después de cambiar s-dian, s-pgn, s-car, s-doc, d-car o d-doc hay que regenerar su copia br-* y recalcular CE-PUB, o el cambio no llega a los clientes. Los datos de Docentes pesan 6,8 MB comprimidos por los videos. Pendiente por tandas (ver documento «Análisis cartilla Docentes»): ampliar funciones de orientador, coordinador y director rural; preguntas para los 15 capítulos que no tienen; simulacro en casos de 3 preguntas; Mi cargo numerado, Plazos, glosario y quiz por lección; fusionar 182 lecciones cortas; áreas delgadas. DIAN y Procuraduría aún dicen «Tu avance se guarda en el navegador donde estudies».

## 13 nov 2026 - cartilla.enc (Docentes, tanda 2: 9 lecciones nuevas para orientador, coordinador, director rural y directivos, y 8 preguntas)
QUE SE HIZO: lecciones nuevas al final de cada capítulo, con etiqueta «Nuevo»: fun-ori 3 (plan operativo anual; ruta de atención y reserva; límites del cargo), esp-fcoo 2 (coordinar lo académico; coordinar la convivencia), esp-dru 2 (requisitos frente al rector; las 24 funciones en una escuela pequeña) más 8 preguntas de caso de 3 opciones (el capítulo no tenía ninguna), fd-ga 1 (dirigir lo académico con evidencias) y fd-gad 1 (Fondo de Servicios Educativos, asignación académica y evaluación de desempeño). Lecciones: 451 a 460. Preguntas: 971 a 979.
POR QUE: el análisis del 13 de noviembre mostró que las funciones del orientador, del coordinador y del director rural estaban explicadas en unas 650 caracteres cada una y que la gestión académica y administrativa del directivo eran los capítulos más delgados. Claudia pidió seguir y aprobó con «publica»; pidió dejar por ahora las preguntas antiguas con 4 opciones.
COMO SE HIZO: sobre el cartilla.enc publicado (commit f56fdf5). Las citas del manual se validan contra el texto de la Res. MEN 3842 de 2022 (falla si el fragmento no está); las de leyes y decretos se reutilizan de las citas ya verificadas dentro de la cartilla, sin escribir ninguna de memoria. Tablas con ancho ajustado al celular. Se regeneró br-ddoc, se comprobaron las otras cinco copias contra su fuente y se recalculó CE-PUB (33335140). Se comprobó que todo lo que está fuera de los datos de Docentes es idéntico a lo publicado. Prueba en Chrome a 400 px con orientador, coordinador, director rural y rector, sin errores ni desbordes.
QUE FALTA: tanda 3, preguntas para los 14 capítulos que aún no tienen (prueba, ant-aula, ant-ori, ant-dir, manual, man-pri, man-sec, man-ori, man-dir, man-areas, esp-pre, esp-prim, esp-rec, esp-coo). Luego: simulacro en casos de 3 preguntas, Mi cargo numerado, Plazos, glosario y quiz por lección, fusionar lecciones cortas (requiere decisión de Claudia) y áreas delgadas.

## 13 nov 2026 - cartilla.enc (Docentes, tanda 3: 32 preguntas para «Tu cargo» de rector, coordinador, preescolar y primaria)
QUE SE HIZO: 8 preguntas de caso en cada capítulo esp-rec, esp-coo, esp-pre y esp-prim, que no tenían ninguna. Tres opciones de largo parejo, respuesta repartida (11/11/10), norma en la explicación y etiqueta «Nuevo». Preguntas: 979 a 1.011.
POR QUE: el análisis del 13 de noviembre encontró 15 capítulos sin preguntas; estos cuatro son contenido del cargo. Claudia aprobó con «publica».
COMO SE HIZO: sobre el cartilla.enc publicado (commit bff93cc); las preguntas salen solo de lo verificado en las lecciones de cada capítulo (Ley 715 art. 10, Decreto 1075, Decreto 1850 compilado, Ley 115 arts. 15, 16 y 21, Decreto 1421). Se regeneró br-ddoc, se comprobaron las otras cinco copias y se recalculó CE-PUB. Prueba en Chrome a 400 px con los cuatro cargos, sin errores.
QUE FALTA: ver la entrada siguiente.

## 13 nov 2026 - cartilla.enc (Docentes, tanda 4: 8 preguntas para el capítulo del manual de funciones)
QUE SE HIZO: 8 preguntas de caso en «El manual de funciones: competencias que se evalúan» (id manual): áreas de gestión del docente y del directivo, límites a la asignación de funciones (num. 3.7), perfil de la media técnica (3.5), el manual como referencia de la evaluación (3.6) y lo que acredita el profesional no licenciado (3.8). Cada explicación cita el manual al pie de la letra, validada contra el texto de la Res. MEN 3842 de 2022. Preguntas: 1.011 a 1.019.
POR QUE: capítulo sin preguntas; Claudia aprobó con «publica».
COMO SE HIZO: sobre la tanda 3 recién publicada; br-ddoc regenerada, otras copias comprobadas, CE-PUB recalculado; prueba a 400 px sin errores.
QUE FALTA: NO se pusieron preguntas en «Sobre el concurso» ni en los tres capítulos de antecedentes, porque el simulacro de Docentes toma preguntas de todos los capítulos del cargo y la regla de Claudia es que el simulacro sea solo de funciones y misionalidad. Tampoco en los cinco «Manual» por cargo y por área (repiten funciones ya cubiertas o son títulos habilitantes). Siguiente tanda aprobada: reforzar áreas delgadas (música, danzas, artes escénicas, artes plásticas y luego tecnología, educación física, filosofía y religión).

## 13 nov 2026 - cartilla.enc (Docentes, tanda 5: educación artística, 2 lecciones y 32 preguntas)
QUE SE HIZO: 2 lecciones nuevas en esp-art («Las tres competencias del área, en palabras del Ministerio»; «Espectador, creador y expositor: los procesos del aula y cómo se evalúan») y 32 preguntas de caso (esp-art 8, esp-mus 6, esp-dan 6, esp-esc 6, esp-pla 6), con etiqueta «Nuevo» al final de cada capítulo. Lecciones 460 a 462; preguntas 1.019 a 1.051.
POR QUE: eran las áreas más delgadas del concurso; Claudia pidió seguir con áreas y aprobó con «publica».
COMO SE HIZO: sobre el cartilla.enc publicado (commit f1fba02). Citas tomadas del Documento 16 del MEN (Orientaciones pedagógicas para la educación artística) y comprobadas contra el texto del PDF, con página verificada. Se regeneró br-ddoc, se comprobaron las otras copias y se recalculó CE-PUB (33401096). Fuera de los datos de Docentes todo es idéntico a lo publicado. Prueba a 400 px con los tres cargos, sin errores.
QUE FALTA: ver la entrada siguiente. REGLA: tras editar d-doc/s-doc hay que regenerar br-* y recalcular CE-PUB.

## 13 nov 2026 - cartilla.enc (Docentes, tanda 6: educación física, filosofía y tecnología, 3 lecciones y 18 preguntas)
QUE SE HIZO: una lección y 6 preguntas de caso en cada capítulo esp-efi (tres competencias, Doc. 15 MEN), esp-fil (crítica, dialógica y creativa, Doc. 14 MEN) y esp-tec (cuatro componentes, Guía 30 MEN), con etiqueta «Nuevo». Fuentes de efi y tec ampliadas. Lecciones 462 a 465; preguntas 1.051 a 1.069.
POR QUE: seguir reforzando áreas delgadas; Claudia aprobó con «publica».
COMO SE HIZO: sobre la tanda 5 recién publicada. Citas comprobadas contra el texto de los PDF del MEN (sin número de página, no se verificó la paginación impresa). br-ddoc regenerada, CE-PUB 33428367. Prueba a 400 px sin errores.
INSTRUCCIONES PARA OTRA IA: tras editar d-doc/s-doc regenerar br-* y recalcular CE-PUB; contenido nuevo con etiqueta «Nuevo» al final del capítulo; no mover el orden de lecciones/preguntas existentes (rompe el avance guardado).
QUE FALTA: religión (esp-rel): conseguir Decreto 4500 de 2006 y Ley 133 de 1994 oficiales antes de escribir. Luego: simulacro en casos de 3 preguntas, Mi cargo numerado, Plazos, glosario y quiz por lección, fusión de lecciones cortas (decide Claudia), preguntas antiguas de 4 a 3 opciones (por ahora se dejan).

## 13 nov 2026 - cartilla.enc (Docentes, tanda 7: educación religiosa, 1 lección y 8 preguntas)
QUE SE HIZO: lección nueva «El Decreto 4500 de 2006, artículo por artículo» (arts. 2 a 8 con cita textual, tabla para ubicar el artículo y clave de examen) y 8 preguntas de caso de 3 opciones en esp-rel, con etiqueta «Nuevo». Decreto 4500 agregado a las fuentes del capítulo. Lecciones 465 a 466; preguntas 1.069 a 1.077.
POR QUE: religión era el último área delgada de la lista; Claudia aprobó con «publica».
COMO SE HIZO: sobre la tanda 6 publicada. Citas validadas contra el PDF oficial del Decreto 4500 bajado de mineducacion.gov.co (falla si el fragmento no está). br-ddoc regenerada, CE-PUB 33440978; resto idéntico. Prueba a 400 px sin errores.
INSTRUCCIONES PARA OTRA IA: tras editar d-doc/s-doc regenerar br-* y recalcular CE-PUB; contenido nuevo con etiqueta «Nuevo» al final del capítulo; no reordenar lo existente (rompe el avance guardado); no citar normas de memoria.
QUE FALTA: no hay citas de la Ley 133 de 1994 (no se pudo abrir el texto oficial; agregar cuando haya PDF o enlace). El archivo del decreto trae el pie con fecha en blanco: no se contrastó con el Diario Oficial. Pendiente: simulacro en casos de 3 preguntas, Mi cargo numerado, Plazos, glosario y quiz por lección, fusión de lecciones cortas (decide Claudia), preguntas antiguas de 4 a 3 opciones.

## 13 nov 2026 - cartilla.enc (Docentes, tanda 8: simulacro en casos de 3 preguntas; cambia el motor s-doc)
QUE SE HIZO: (1) Datos: 13 casos con 3 preguntas cada uno (39 preguntas, etiqueta «Nuevo»): fun-aula 4 casos, fun-ori 3, esp-frec 3, esp-fcoo 3. Cada pregunta lleva el campo `caso` con el mismo texto del caso; las 3 preguntas de un caso se reconocen porque comparten ese texto. Preguntas 1.077 a 1.116. (2) Motor s-doc, cuatro cambios: el simulacro con cronómetro agrupa las preguntas por `caso`, pone primero los casos completos (en orden al azar) y luego completa con preguntas sueltas; la práctica por capítulo baraja por casos sin partirlos; el recuadro dice «Caso · pregunta k de 3»; las preguntas con `caso` no entran a las fichas de repaso; texto de la tarjeta del simulacro actualizado.
POR QUE: regla de Claudia: los simulacros de todos los concursos van en casos con 3 preguntas, solo de funciones y misionalidad, como DIAN. Aprobó con «publica».
COMO SE HIZO: sobre la tanda 7 publicada (3f19060). Cada explicación cita la función del manual (Res. MEN 3842 de 2022) validada contra el texto (falla si el fragmento no está). Opciones de largo parejo, respuesta repartida por igual entre A, B y C. Se regeneraron br-doc y br-ddoc, CE-PUB 33478243. Prueba a 400 px: simulacro de 15 con docente de aula, orientador, rector y coordinador; casos completos y en orden, sin errores ni desbordes.
INSTRUCCIONES PARA OTRA IA: para agregar un caso, añadir al final del capítulo 3 preguntas con el MISMO texto en `caso` (idéntico carácter por carácter) y `nuevo:true`; no intercalar otras preguntas entre ellas. Tras editar s-doc o d-doc regenerar br-doc/br-ddoc y recalcular CE-PUB. No reordenar preguntas existentes.
QUE FALTA: hay pocos casos por cargo (3 o 4): quien repite el simulacro ve los mismos; escribir más. Preescolar, primaria y director rural usan los casos generales (aula o rector), sin casos propios. Luego: Mi cargo numerado, Plazos, glosario y quiz por lección, fusión de lecciones cortas (decide Claudia), preguntas antiguas de 4 a 3 opciones, citas de la Ley 133 de 1994 en religión.

## 14 nov 2026 - cartilla.enc y sitio.pak (Docentes: título de derecho y pruebas de 10 preguntas)
QUE SE HIZO: (1) Cartilla Docentes: se quita que el título de derecho habilita docente de aula. Cambian 4 textos: Ciencias sociales y Ciencias económicas y políticas ("por medida cautelar del Consejo de Estado (inclusión provisional), derecho") y el ejemplo general de títulos por área, que ahora dicen que derecho ya no habilita docente de aula; y el caso del profesional no licenciado, que ya no cita al abogado. (2) Sitio: se quitan las menciones a la prueba de 10 preguntas: el bloque de la portada ahora dice «Empieza gratis» (cuenta gratis y simulacro), el botón del recorrido dice «Crear mi cuenta gratis» y lleva a #gratis, y la descripción de 322 páginas de cargos de la Procuraduría dice «Empieza gratis con un simulacro.».
POR QUE: simulador de la CNSC (9 nov 2026): desde la decisión del Consejo de Estado del 27 ago 2026, ejecutada el 13 oct, derecho no habilita docente de aula ni orientador (sí rector, coordinador y director rural). Y Ariel indicó que las pruebas de 10 preguntas ya no sirven.
COMO SE HIZO: sobre cartilla.enc y sitio.pak publicados. d-doc editado con 4 reemplazos exactos (aserciones de una sola coincidencia); br-ddoc regenerada (brotli 11, comprobada contra d-doc) y CE-PUB recalculado (33367319, apunta a pub-data); las otras cinco copias br-* sin cambio. Descifrado de ida y vuelta verificado, firma del paquete verificada, carga en Chrome a 400 px sin errores (70 bloques de Docentes).
QUE FALTA: confirmar cuántas preguntas tiene el simulacro gratis de Procuraduría y CAR; la página /guias/prueba-el-metodo sigue publicada (revisar si se quita). Las preguntas de práctica de Docentes no se revisaron una a una.

## 14 nov 2026 - cartilla.enc (Docentes: 28 preguntas nuevas de razonamiento cuantitativo y lectura crítica)
QUE SE HIZO: «Razonamiento cuantitativo en el aula» pasa de 19 a 35 preguntas (+16) y «Lectura crítica en el contexto escolar» de 18 a 30 (+12). Cuantitativo: edades, fracciones del día, rendimiento de marcadores, proporción inversa, descuentos sucesivos, escala de un plano, probabilidad simple, mediana, asistencia promedio, conversión de unidades, porcentaje de porcentaje, presupuesto, horario de jornada, aumento y disminución, nota mínima necesaria y combinaciones. Lectura: ordenar frases, vocabulario en contexto, función del texto, inferencias válidas, tesis, lectura de tabla con variación porcentual, ambigüedad, ironía, razonamiento con premisas y conectores.
POR QUE: la prueba de aptitudes y competencias básicas pesa 55 % y es eliminatoria (mínimo 60 docentes y 70 directivos); evalúa lectura crítica y razonamiento cuantitativo, y esos dos capítulos eran los más delgados. El material de Drive «Material de estudio concurso docente MEN» (100 preguntas, 2021) se usó solo como referente de formato; ninguna pregunta se copió: son originales, con contextos de colegio.
COMO SE HIZO: sobre cartilla.enc publicado (commit 967b313). Cada resultado numérico se comprobó por código antes de escribir la explicación; opciones barajadas con semilla fija para repartir la respuesta correcta (0: 7, 1: 6, 2: 6, 3: 9). d-doc reserializado sin diferencias (comprobado: idéntico al original antes de agregar), br-ddoc regenerada y CE-PUB recalculado (33492971); otras cinco copias br-* sin cambio. Descifrado de ida y vuelta verificado y carga en Chrome a 400 px sin errores.
QUE FALTA: ninguna pregunta verifica norma, por diseño (son de la parte de aptitud). Pendiente: «competencias blandas» ya cubierta en «Ética y ciudadanía»; revisar las preguntas de práctica de los demás capítulos una a una.

## 14 nov 2026 - cartilla.enc (Docentes: capítulos reorganizados, de 70 a 41 bloques)
QUE SE HIZO: se fusionan 29 capítulos en sus afines, sin perder lecciones ni preguntas. Aptitudes (lectura crítica + razonamiento cuantitativo); Competencias comportamentales + ética y ciudadanía + psicotécnica y entrevista; Estatuto docente + sistema escolar (Ley 715) + evaluación de desempeño; Convivencia + inclusión + evaluar para aprender + talleres de casos; las tres gestiones (administrativa, comunitaria) dentro de la gestión académica del docente de aula y del orientador, y las cuatro del directivo en una; manual de secundaria + títulos por área; manual de orientador y de directivos + sus antecedentes; Ciencias naturales (física, química, biología y práctica) y Educación artística (música, danzas, escénicas, plásticas) en un solo capítulo; práctica de aula dentro de matemáticas, lengua e inglés. Docente de secundaria pasa de 47 a 12 capítulos aprox., primaria 11, orientador 9, directivo 9.
POR QUE: Ariel pidió que los capítulos que van juntos queden en uno solo.
COMO SE HIZO: en d-doc cada bloque absorbido se agrega al final del que sobrevive (mismo id), con prefijo en el título de cada lección y marca "mg"; se unen preguntas y fuentes. En la app (DOCAPP): listas NV, ESP y ORDER con los ids nuevos; build() calcula los índices y dmigr() migra el avance guardado (lecciones estudiadas, mejor puntaje por capítulo y "continuar") una sola vez por bloque (marca S.mig3); un enlace viejo #/c/<id absorbido> redirige al capítulo nuevo. br-ddoc regenerada y CE-PUB recalculado (33463583). Probado en Chromium a 400 px con los 5 niveles y 6 convocatorias: 0 errores y avance migrado bien.
QUE FALTA: pra-soc se queda aparte (la comparte primaria con secundaria). Si alguien tenía progreso con otra convocatoria distinta a la activa al abrir, esas lecciones no se migran.

## 14 nov 2026 - cartilla.enc (Docentes: casos más complejos, tanda 1)
QUE SE HIZO: 41 preguntas situacionales básicas se reescriben como casos completos (45 apariciones, porque varias estaban repetidas en fa-ga, fo-ga y fd-gd). Aula: 16 (comprensión lectora, plan de área, emergencia, evaluación y reclamos, datos de salud, maltrato, ideas de hacerse daño). Orientador: 11 (vocacional, reserva con la familia, saque de clase, riesgo suicida, violencia intrafamiliar, discriminación, remisión a salud y comisaría). Directivos: 14 (consejo directivo, proveedor, ausencias y llegadas tarde, queja, vacante, redes sociales, rendición de cuentas, director rural, situación tipo I).
POR QUE: Ariel dijo que los casos de todos los cargos estaban muy básicos. Antes eran de una línea con tres opciones obvias; ahora traen contexto (grado, cifras, actores, presión), cuatro opciones todas plausibles y una explicación que dice por qué fallan las tentadoras.
COMO SE HIZO: se reemplazan q, o, a y e por coincidencia exacta del enunciado viejo; se conservan niv, nuevo y caso. Correctas barajadas con semilla fija (pos. 0:11, 1:11, 2:14, 3:9) y distractores alargados con una razón tentadora para que la correcta no sea siempre la más larga. Normas solo las que ya citaba el capítulo (Ley 1620/2013, Decreto 1965/2013, Ley 1098/2006, Decreto 1075/2015, Ley 715/2001, Ley 1581/2012, Ley 1616/2013, Constitución art. 29). d-doc comprobado idéntico al reserializar; br-ddoc regenerada; CE-PUB 33503544. Chromium 400 px, 5 niveles, 0 errores.
QUE FALTA: quedan unas 800 preguntas por subir de nivel (cc, gestión académica de primaria, áreas, normas, preescolar y primaria, fun-aula, fun-ori). Revisar los artículos exactos de Ley 1098 y Ley 2025 con un abogado/educador antes de la próxima tanda.

## 14 nov 2026 - cartilla.enc (Docentes: casos más complejos, tanda 2)
QUE SE HIZO: 37 preguntas situacionales básicas pasan a casos completos. Competencias comportamentales (16: liderazgo con equipo desmotivado, docente nuevo, crítica pública, acoso, padre molesto, compañero que no entrega, enfoques distintos, plazos, mediación, regalo por una nota, cambio de horario, error en una nota, materiales, estudiantes sin desayuno, resultados bajos); ciencias sociales (5); ética (4); economía y política (4); ciencias naturales (6: sin laboratorio, salpicadura, circuito, residuos, microescala, evolución); lengua (1) e inglés (1).
POR QUE: continúa el pedido de Ariel de subir el nivel de los casos de todos los cargos.
COMO SE HIZO: igual que la tanda 1 (reemplazo por enunciado exacto, se conservan niv/nuevo/caso, correctas barajadas con semilla 15112026). Como las correctas salían siempre más largas, se agregó a una incorrecta por ítem una cola plausible para que la más larga no delate la respuesta. d-doc idéntico al reserializar; br-ddoc regenerada; CE-PUB 33529971. Chromium 400 px 5 niveles, 0 errores.
QUE FALTA: ~760 preguntas por subir (gestión académica de primaria, esp-len/ing/mat restantes, normas 1278/1620, fun-aula/fun-ori, preescolar y primaria, psicotécnica). Las preguntas de definición pura (art. 4, 5, 6 del Decreto Ley 1278) no se convierten en caso.

## 14 nov 2026 - cartilla.enc (Docentes: casos más complejos, tanda 3, primaria y preescolar)
QUE SE HIZO: 21 preguntas de gestión académica de docente de aula (preescolar y primaria) pasan a casos completos: confusión b/d, comprensión lectora en 1.°, niña de transición que se aísla, suma con llevada, aula multigrado, lectura no fluida en 3.°, familia que dice «solo juegan», pensamiento científico, estudiante aislado, baja visión, discapacidad auditiva, PIAR, repartir en partes iguales, ritmos distintos, fracciones, huerta escolar, retroalimentación de cuaderno, evaluación formativa, rúbrica y madre molesta.
POR QUE: continúa el pedido de Ariel de subir el nivel de los casos de todos los cargos.
COMO SE HIZO: reemplazo por enunciado exacto, se conservan niv/nuevo/caso, correctas barajadas (semilla 15112026); la opción más larga queda repartida entre correcta e incorrectas. d-doc idéntico al reserializar; br-ddoc regenerada; CE-PUB 33543194. Chromium 400 px, 5 niveles, 0 errores.
QUE FALTA: ~740 preguntas (normas 1278 y 1620, fun-aula, fun-ori, esp-fpre/fpri/fare, pra-soc, esp-prim/pre, lengua, inglés y matemáticas restantes, fa-gad/gco, fo-gad/gco, fd-ga/gad/gco).

## 14 nov 2026 - cartilla.enc (Docentes: casos más complejos, tanda 4, funciones de aula y orientador)
QUE SE HIZO: 24 preguntas cortas de «Tus funciones» pasan a casos completos: 16 de docente de aula (referentes del MEN, Escuela Nueva, maltrato en casa, barreras de aprendizaje, reclamo de nota, PAE, personero, inasistencia, proporcionalidad en zona cafetera, contabilidad del Fondo, plan de área, DUA, diagnóstico, daño de un equipo) y 8 de orientador (sanción pedida por el rector, carpeta de un estudiante, proceso socio-ocupacional, salud mental, alertas de deserción, crisis con ideas de hacerse daño, docente que humilla a un estudiante).
POR QUE: continúa el pedido de Ariel de subir el nivel de los casos de todos los cargos.
COMO SE HIZO: igual que las tandas anteriores; para evitar que la correcta sea siempre la más larga se alarga una incorrecta cuando hacía falta (queda la correcta más larga en 1 de 24). d-doc idéntico al reserializar; br-ddoc regenerada; CE-PUB 33559524. Chromium 400 px, 5 niveles, 0 errores.
QUE FALTA: ~715 preguntas (fun-aula 16–35 y fun-ori 10–18 ya eran largas; faltan esp-fpre/fpri/fare, esp-prim/pre, pra-soc, lengua, inglés y matemáticas restantes, fa-gad/gco, fo-gad/gco, fd-ga/gad/gco, nor-dir, fun-norm).

## 14 nov 2026 - cartilla.enc (Procuraduría: lección nueva del MIPG según Función Pública v7)
QUE SE HIZO: lección nueva con la marca NUEVO al final del capítulo «Sistemas de gestión y control interno» (SG) de la cartilla de Procuraduría: «MIPG según Función Pública (Manual Operativo versión 7, 2026): 6 dimensiones y 20 políticas». Trae términos clave, la definición literal del Manual (cap. 2), las 6 dimensiones con las políticas de cada una (sec. 1.4 a 6.4 del Manual), el Decreto 995 de 2026 (política 20, Gestión ambiental institucional; expedido el 4 de agosto y publicado el 5 de agosto de 2026, D.O. 53.578), un cuadro MIPG frente al MiPGN de la Procuraduría (11 dimensiones y 26 políticas; Resolución 239 de 2024, art. 2: preside el Secretario General), un caso y la fuente.
POR QUE: Función Pública pasó el MIPG de 7 dimensiones y 19 políticas a 6 y 20 (Manual v7, 28 de agosto de 2026). La cartilla solo enseñaba la versión anterior. La Procuraduría no ha publicado cambios a su MiPGN (sigue con 7 operacionales), por eso no se borra nada: se enseñan las dos versiones con su fuente.
COMO SE HIZO: se agrega un bloque en el script s-pgn justo antes de add("USU",...), con la 4.ª posición de la tupla en 1 (muestra NUEVO en la lista y el encabezado) y b.nuevo=1. Va al final del capítulo, así que no cambian los índices del avance guardado (S.temas). No se tocaron los textos «siete dimensiones» ni «19 políticas» ya existentes. CE-PUB recalculado en bytes (33566298). Control: node --check del script s-pgn sin errores; prueba del bloque aislado (la lección se arma con 3 tablas); la página carga sin errores de script. No se probó la pantalla del alumno de Procuraduría porque exige código de acceso.
QUE FALTA: decidir si se actualizan o se anotan los textos que dicen «siete dimensiones» o «19 políticas» (≈137 sitios en DIAN, Procuraduría, CAR y Docentes); agregar la sentencia C-030 de 2023 (función disciplinaria de la Procuraduría, administrativa, con revisión del Consejo de Estado); abrir la Resolución 124 de 2020 y su anexo para confirmar cifras; revisar el peso 70 % del cargo 1AS y la Resolución 298 de 2026. Notas de verificación guardadas en Drive: CONCURSOS / «MIPG - Procuraduría vs Función Pública».

## 14 nov 2026 - cartilla.enc (Docentes: casos más complejos, tanda 5, rector y coordinador)
QUE SE HIZO: 37 preguntas cortas de directivos pasan a casos completos (45 apariciones, porque algunas se repiten en varios capítulos): gestión directiva (rector nuevo con baja asistencia, autoevaluación por las cuatro áreas de la Guía 34, indicador de deserción, tipo II con ciberacoso, coordinador que asume disciplina, órdenes que chocan, delegar jornadas, manual de convivencia, PIAR, plan de área, reclamo de nota con el SIEE, observación de aula, Saber 11.°, lectura en 3.°, aprendizaje por proyectos, presupuesto del Fondo, obsequio de proveedor, evaluación de una docente antigua, conflicto de horarios, consejo de padres), funciones frecuentes del rector (26 horas, informe a los seis meses, evaluación con mala relación, cupos de diplomado, media técnica, Consejo Académico, descuento sin cotizaciones) y del coordinador (inducción, planeaciones, reuniones de área, estudiante con bajo rendimiento y peleas, mallas de 5.° y 6.°).
POR QUE: continúa el pedido de Ariel de subir el nivel de los casos de todos los cargos.
COMO SE HIZO: reemplazo por enunciado exacto, se conservan niv/nuevo/caso; correctas barajadas (semilla 15112026); para que la correcta no sea siempre la más larga se amplían dos incorrectas con una aclaración entre paréntesis (queda la más larga en 6 de 45). Explicaciones con las normas ya usadas en los capítulos (Res. MEN 3842 de 2022, Decreto Ley 1278 de 2002 arts. 6 y 32, Ley 115 arts. 87 y 145, Ley 715 art. 10, Decreto 1965 arts. 40 y 43, Decreto 1421, Decreto 1075, Decreto 1286). d-doc idéntico al reserializar y el resto del archivo idéntico (control byte a byte fuera de d-doc, br-ddoc y CE-PUB); br-ddoc regenerada; CE-PUB 33588405. Chromium 400 px, 5 niveles, 0 errores.
QUE FALTA: ~680 preguntas (nor-1278 y nor-conv restantes, nor-dir, esp-fpre/fpri/fare, esp-prim/pre, pra-soc, lengua, inglés y matemáticas restantes, fa-gad/gco, fo-gad/gco, fd-ga/gad/gco, fun-norm).

## 14 nov 2026 - cartilla.enc (Docentes: directivos, tanda A de contenido nuevo)
QUE SE HIZO: 9 lecciones nuevas con marca NUEVO, 23 preguntas situacionales nuevas y el primer glosario de Docentes (bloque «Conceptos y normas» con definiciones literales). Rector: Fondo de Servicios Educativos (quién aprueba, quién ordena, en qué se puede gastar y prohibiciones); el año del Fondo (presupuesto, flujo de caja, adiciones, traslados, informes, informe al alcalde en municipios no certificados); horario, 40 semanas, intensidades mínimas y jornada laboral. Coordinador: asignación académica (20/25/22) y número de coordinadores por matrícula; SIEE, promoción, promoción anticipada, cupo garantizado y reclamaciones; las 5 semanas de desarrollo institucional. Director rural: centro educativo frente a institución (Ley 715 art. 9) y director rural (150 estudiantes); Escuela Nueva (qué es rural, cinco componentes); el Fondo en un centro rural (salidas, semovientes, lo que no se paga).
POR QUE: primera tanda del plan de la auditoría de Docentes (directivos), pedida por Ariel.
COMO SE HIZO: textos literales copiados del Gestor Normativo de Función Pública el 14-nov-2026: Decreto 1075 de 2015 arts. 2.3.1.6.3.2 a 2.3.1.6.3.6, 2.3.1.6.3.11 a 2.3.1.6.3.14, 2.4.3.1.2, 2.4.3.2.1 (con la remisión al Decreto 277 de 2025), 2.4.3.2.4, 2.4.3.3.3, 2.3.3.3.3.4, 2.3.3.3.3.6, 2.3.3.3.3.7, 2.3.3.3.3.11, 2.3.3.5.7.1, 2.3.3.5.7.2, 2.4.6.1.2.1 a 2.4.6.1.2.3; Ley 715 de 2001 art. 9. Lecciones con términos clave, norma literal, explicación, caso y «Cómo te lo preguntan». Lecciones al final de esp-rec, esp-coo y esp-dru, más el campo conceptos (genera la lección «Conceptos y normas» y alimenta el glosario). Ojo: la lección «Fuentes y normas del capítulo» de esos tres capítulos cambia de posición; si alguien la había marcado como estudiada, la marca queda en otra lección. Opciones barajadas (semilla 14112026) y dos incorrectas ampliadas con una aclaración entre paréntesis (la correcta es la más larga en 1 de 21 revisadas). Control: resto del archivo idéntico byte a byte fuera de d-doc, br-ddoc y CE-PUB (33649385); Chromium 400 px en los 5 niveles sin errores; capítulo del director rural revisado con las 5 lecciones nuevas y su glosario.
QUE FALTA (tanda B de directivos): Guía 34 completa; matrícula y SIMAT; PAE; evaluación anual y período de prueba del personal; situaciones administrativas; control de asistencia y novedades. Faltan unas 130 preguntas para llegar a la meta de los tres cargos.

## 14 nov 2026 - cartilla.enc (Docentes: directivos, tanda B1, Guía 34)
QUE SE HIZO: 4 lecciones nuevas con marca NUEVO en «Competencias funcionales del directivo docente» (fd-gd, que ven rector, coordinador y director rural): las cuatro áreas de gestión y sus procesos; la ruta del mejoramiento en tres etapas y sus pasos (horizonte de tres años); metas e indicadores de proceso y de resultado con su ficha; la escala existencia, pertinencia, apropiación y mejoramiento continuo. 14 preguntas situacionales nuevas y 5 conceptos al glosario del capítulo.
POR QUE: tanda B del plan de directivos; Ariel subió el PDF de la Guía 34 del MEN.
COMO SE HIZO: lectura del PDF (Guía para el mejoramiento institucional, Cuadros 3 y 4, num. 1.11, etapa 2 pasos 2 y 3, Anexo 1). Cuadros y explicaciones son síntesis propia; las citas textuales son breves y llevan la fuente. Lecciones al final de fd-gd y campo conceptos (la lección «Fuentes y normas del capítulo» de fd-gd cambia de posición). Opciones barajadas (semilla 14112027), con aclaraciones entre paréntesis en incorrectas cuando hacía falta (la correcta no es la más larga en ninguna de las 14). Control: resto del archivo idéntico byte a byte fuera de d-doc, br-ddoc y CE-PUB (33675248); Chromium 400 px, 5 niveles, 0 errores; fd-gd revisado con director rural.
QUE FALTA (tanda B2): matrícula y SIMAT; PAE; evaluación anual y período de prueba del personal; situaciones administrativas; control de asistencia y novedades.

## 14 nov 2026 - cartilla.enc (Docentes: directivos, tanda B2, matrícula, PAE y evaluación de desempeño)
QUE SE HIZO: 4 lecciones nuevas con marca NUEVO y 15 preguntas situacionales. En «Tus funciones como rector o director rural» (esp-frec, que ven rector y director rural): matrícula y SIMAT (competencias del rector, cinco etapas, orden de prioridad de cupos, retiro sin exigir constancia, reserva de datos); el PAE en el establecimiento (priorización por la entidad territorial, ajustes del rector con el CAE con soporte en SIMAT, CAE presidido por padres); evaluación anual de desempeño (tres meses, quién evalúa, 70/30, escala 1-100, reposición y apelación, impedimentos, consecuencias para docentes y directivos). En esp-coo: el papel del coordinador en la evaluación (apoya con evidencias; evalúa el rector). 4 conceptos al glosario de esp-frec. Se corrige la explicación de la pregunta de tanda 5 sobre evaluar a un docente con relación tensa: ahora menciona la vía del impedimento si hay causal legal.
POR QUE: tanda B del plan de directivos; Ariel subió la Res. 7797 de 2015, la Res. 335 de 2021 y la Guía 31.
COMO SE HIZO: textos literales de los PDF subidos (Res. MEN 7797 de 2015 arts. 3, 6, 10, 11, 12, 13, 23, 25, 31; Res. UApA 00335 de 2021 arts. 3, 4, 5, 10, 11) y del Gestor Normativo (Decreto 1075 de 2015 arts. 2.4.1.5.1.5, 2.4.1.5.1.6, 2.4.1.5.2.1, 2.4.1.5.2.6, 2.4.1.5.2.7, 2.4.1.5.3.2 a 2.4.1.5.3.4, que compilan el Decreto 3782 de 2007), más la Guía 31 del MEN para el ejemplo de ponderación. Opciones barajadas (semilla 14112028). Control: resto del archivo idéntico byte a byte fuera de d-doc, br-ddoc y CE-PUB (33707473); Chromium 400 px, 5 niveles, 0 errores; esp-frec revisado con rector.
ALERTA PARA REVISAR (no se cambió): las 5 lecciones «Evaluación de desempeño» de nor-1278 citan el «Manual de la evaluación de desempeño (MEN)» anterior (escala de 1 a 6 por aspecto, 60 % de 84 o de 90 puntos, Formatos A y B). La norma vigente (Decreto 1075 de 2015, cap. 2.4.1.5, Decreto 3782 de 2007) usa competencias 70/30 y escala de 1 a 100. Hay que decidir si se reescriben.
QUE FALTA (tanda B3): situaciones administrativas del personal (permisos, licencias, comisiones, encargos, vacaciones) y novedades; período de prueba.

## 15 nov 2026 - cartilla.enc (copias comprimidas br-pgn y br-doc regeneradas)
QUE SE HIZO: se regeneraron br-pgn y br-doc desde su fuente (s-pgn y s-doc). Las otras cuatro copias ya estaban al día.
POR QUE: error de las sesiones del 14 nov: se editaron s-pgn (lección «MIPG según Función Pública», commit a51b10a) y s-doc (migración de avance de la fusión de capítulos, commit af48be5) sin regenerar su copia Brotli, que es la que el servidor entrega a los clientes. Resultado: a los clientes de Procuraduría no les llegaba la lección del MIPG v7, y a los de Docentes no les llegaban la migración del avance guardado ni la redirección de enlaces de capítulos fusionados. Los datos de Docentes (d-doc y br-ddoc) sí estaban al día, así que las lecciones y casos nuevos sí llegaban. Con la copia vieja, la cartilla de Docentes cargaba sin errores en los 5 niveles (comprobado).
COMO SE HIZO: cada copia se verificó descomprimiéndola contra su fuente; CE-PUB 33707473 sin cambio; Chromium 400 px, 5 niveles, 0 errores.
QUE FALTA: nada de esto. Recordatorio: aplicar siempre la regla de regenerar br-* tras editar s-* o d-*.

## 15 nov 2026 - sitio.pak, php.pak, cartilla.enc (página Material de estudio Procuraduría, títulos en Public Sans, enlace en el menú)
QUE SE HIZO: (1) Página nueva /guias/material-de-estudio-procuraduria-2026 para posicionar «material de estudio concurso Procuraduría 2026»: documentos oficiales en línea de tiempo (Res. 076, 108 y 133 de 2026, manual de funciones, diccionario de competencias), pesos por nivel con pestañas, barras y calculadora de puntaje ponderado (70/20/10 y 60/20/20, mínimo 65 eliminatorio), 12 ejes en tarjetas que se voltean, material gratis, la cartilla por cargo (desde $40.000 hasta $55.000), preguntas frecuentes; datos estructurados Article, BreadcrumbList y FAQPage; agregada al sitemap. (2) Menú «Concursos» de las 901 páginas: nueva línea «↳ Material de estudio concurso Procuraduría» bajo Procuraduría 2026. (3) /procuraduria: título «Prueba gratis: diez preguntas…», textos en tú («Pide tu acceso», «Escríbenos y te indicamos…», «de tu concurso»), recuadro que enlaza a la página nueva, la guía de primera en «Guías de estudio sin costo», respuesta de «¿Puedo probar antes de pagar?» (también en el JSON-LD) con la prueba, el simulacro y el material. (4) Títulos h1-h3 de todo el sitio y de la cartilla en Public Sans 600/700 (OFL, servida desde api.php?a=font&f=ps6/ps7) y sin resaltado de color en h1; el logo no cambia. Regla en api.php (fcss) con selector :is(h1,h2,h3):not(#ce-z) para ganar a los estilos de cada página. Versión de la hoja de fuentes cambiada a ?a=fcss&v=2 en las 901 páginas, la nueva y el encabezado de la cartilla, porque la anterior se guardaba un año en caché.
POR QUE: pedido de Ariel (página para Google, títulos más serios, diseño más interactivo); aprobó las maquetas y dijo «Publica».
COMO SE HIZO: plantilla de guias/ebook-gratis; Playwright 400 y 1280 px con servidor local: 0 errores, sin desborde; 12 enlaces internos verificados; HMAC y zip verificados al empacar. Para revertir la fuente: quitar las 4 líneas de Public Sans en fcss (api.php). CE-PUB 33707481 (el enlace de la cartilla está fuera de los scripts s-*, así que las copias br no cambian).
QUE FALTA: menú igual en todos los anchos de pantalla (hoy Noticias, Precio y Preguntas se ocultan por debajo de ~1.300 px), sacar «Volver a la búsqueda» de la barra en las páginas de cargo y poner el encabezado normal en pagar.html (maqueta pendiente). Pedir indexación en Search Console. Confirmar cuántas preguntas tiene el simulacro gratis de Procuraduría.

## 15 nov 2026 - sitio.pak, php.pak (menú superior igual en todas las páginas)
QUE SE HIZO: (1) Desde 641 px de ancho, todas las páginas muestran las mismas opciones del menú: Inicio, Concursos, Noticias, Precio y Preguntas (antes Noticias, Precio y Preguntas se ocultaban por debajo de 1.340 px y por debajo de 1.280 px quedaba solo Inicio). Para que quepan, los botones de la derecha se retiran en este orden cuando falta espacio: Facebook y modo oscuro (≤1.340 px), Suscríbete y WhatsApp (≤1.260 px; WhatsApp sigue en el botón flotante), nombre del logo (≤1.000 px, queda el ícono). En celular (≤640 px) sigue la barra inferior. (2) «← Volver a la búsqueda» sale de la barra en las 837 páginas de cargo y listados de cargos y pasa justo debajo de la franja del concurso (conserva id="back" donde lo tenía). (3) pagar.html usa ahora el mismo encabezado, menú desplegable, barra inferior móvil y scripts que el resto (copiados de terminos.html); los estilos genéricos «header» propios de pagar se limitaron a header.pghd para que no pisen el encabezado nuevo; carga la hoja de fuentes v=2.
POR QUE: Ariel pidió que el contenido del menú sea igual en todas las páginas («Todos deben ser iguales»), también en la de pago.
COMO SE HIZO: reglas en api.php (fcss) con :not(#ce-z) para ganar a los estilos de cada página; prueba con Playwright en 19 anchos entre 641 y 1.440 px en inicio y una página de cargo (ninguna opción se corta ni desborda); pagar.html probado en 400, 900 y 1.440 px sin errores de script, con el desplegable funcionando y el formulario de pago visible; encabezado comparado contra terminos.html (idéntico). Para revertir: quitar las líneas del bloque «menu igual» en fcss.
QUE FALTA: nada de esto.

## 16 nov 2026, 10:55 — Noticia DIAN 2676 (resultados) y botón para compartir en todas las noticias
- QUÉ SE HIZO: nueva noticia guias/noticia-dian-2676-resultados-prueba-escrita-noviembre (resultados iniciales esperados entre el 21 y el 30 de noviembre, reclamaciones y definitivos), aclarando que no es aviso oficial de la CNSC. Pasa a ser la principal en guias/noticias-concursos (la anterior de DIAN baja a "Últimas noticias") y entra al sitemap. Las 5 noticias tienen ahora el bloque "Compartir esta noticia" (Facebook, WhatsApp, X, LinkedIn, Telegram, Copiar resumen).
- POR QUÉ: Ariel pidió que al compartir cualquier noticia se copie solo un resumen con el enlace y al final "✍️ concursosdelestado.com", para que la persona solo pegue en su publicación.
- CÓMO SE HIZO: cada noticia lleva su resumen en <script type="text/plain" id="ce-copy">. El script ce-share-js copia resumen + enlace (?f=red, para medir de dónde llegan) + firma y abre la red. También hace que el botón flotante "Compartir" copie el resumen en las noticias (antes solo copiaba el enlace). Probado en navegador: el portapapeles termina en la firma en las 5 noticias, sin errores.
- QUÉ FALTA: toda noticia nueva debe salir con su bloque y su resumen.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 11:10 — Tarjeta propia para redes en cada noticia + instrucciones para la IA
- QUÉ SE HIZO: cada una de las 5 noticias tiene ahora su tarjeta de 1200x630 (og-<slug>.png en la raíz) en vez de la genérica og-guias.png (en X salía og-tips-examen-dian.png). Se actualizaron og:image, og:image:alt, twitter:image (+ twitter:image:alt) y la imagen del NewsArticle en el JSON-LD. Se escribió README.md con las instrucciones para la IA y la "Regla de las noticias", y se guardaron los generadores en herramientas/noticias/ (share.py, mkog.py, logo.svg).
- POR QUÉ: Ariel pidió que cada noticia se cree con su tarjeta, para que al compartirla no salga la tarjeta general de la página. También pidió dejar siempre en el commit las instrucciones y comentarios para la otra IA.
- CÓMO SE HIZO: tarjetas en HTML renderizadas con Playwright (fuentes Public Sans, Source Serif, IBM Plex Mono); maqueta aprobada por Ariel. Verificado: 0 referencias a la tarjeta genérica en las noticias.
- QUÉ FALTA: Ariel debe pasar los 5 enlaces por el depurador de Facebook (Volver a extraer) para que olvide la tarjeta vieja. REGLA PERMANENTE: toda noticia nueva sale con tarjeta propia, bloque Compartir y resumen (ver README.md).
- Para volver atrás: revertir este commit.

## 16 nov 2026, 12:30 — Cuarto ebook gratis: Guía de estudio del concurso docente 2026
- QUÉ SE HIZO: nuevo ebook "Guía de estudio: concurso docente 2026" (24 páginas ilustradas: los cuatro componentes de la prueba de aptitudes, normas citadas al pie de la letra —DL 1278 arts. 4 y 5, Ley 115 art. 73, Decreto 1965 art. 40, Decreto 1421, Res. MEN 3842—, SIEE, convivencia, inclusión/PIAR, competencias por cargo, psicotécnica, 7 casos con respuesta razonada, plan y glosario). Página /guias/ebook-guia-estudio-docente (mismo formulario y entrega por correo que el ebook docente), tarjeta en /guias, sitemap e imágenes og-ebook-gdoc*. Servidor (php.pak): id "gdoc" en _suscripcion.php, descargar.php (Drive 1UWA_P8dZuWOv0AsS9WWZWAlEbqO_X2zN, compartido con enlace), confirmar.php (solo correo, igual que "doc"), acceso/lib.php (marcador {enlace_ebook_gdoc}) y acceso/chat_core.php (el bot ahora dice que hay CUATRO ebooks).
- POR QUÉ: Ariel pidió un ebook con la guía de estudio del concurso docente, muy pedagógico e ilustrado, publicado en la web y en el Drive, con imagen y copy para promocionarlo.
- CÓMO SE HIZO: contenido tomado de las lecciones ya verificadas de la cartilla Docentes, del Anexo técnico 2026 y de la Res. 3842 de 2022; HTML con ilustraciones SVG propias renderizado a PDF con Playwright. Fuentes en herramientas/ebook-guia-docente/ (build.py, content.py, ill.py, promo.py). Formulario probado en navegador: envía ebook "gdoc" y muestra el mensaje de envío al correo. Sintaxis PHP verificada (php -l).
- QUÉ FALTA: Ariel debe pedir indexación de la página nueva en Search Console. No se incluyen preguntas sobre etapas del concurso (regla del 6 nov). Cuando la CNSC publique la Guía de orientación, revisar el ebook.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 13:10 — Docentes, tanda E1: lecciones más completas para primaria y preescolar
- QUÉ SE HIZO: revisión del concurso Docente: de 483 lecciones, 276 tienen menos de 1.500 caracteres (las más cortas: esp-nat, esp-art, esp-ing, esp-mat, esp-len, man-sec, prueba y los bloques esp-* de cada área). Se reescribieron en el sitio (mismo título y posición, marcadas "nuevo") las 6 lecciones más cortas de "Tu cargo: docente de primaria" y las 4 de "Tu cargo: docente de preescolar": pasan de 500 a 900 caracteres a entre 1.700 y 3.300, con caso inicial, tablas, norma, explicación simple, errores frecuentes y "Para el examen". Temas nuevos dentro de ellas: las nueve áreas del art. 23 de la Ley 115, referentes de calidad (lineamientos, estándares, DBA, mallas), proyectos transversales del art. 14, cinco componentes de la lectura, momentos de la escritura, cinco pensamientos y procesos matemáticos, concreto-pictórico-abstracto, problemas aditivos, DUA, Escuela Nueva, planeación hacia atrás, tipos de evaluación, actividades rectoras, propósitos de las Bases Curriculares, alfabetización emergente, transiciones y cuidado. Se agregan 16 preguntas de casos (9 primaria, 7 preescolar) y 12 conceptos al glosario.
- POR QUÉ: Ariel pidió revisar el concurso docente y hacer lecciones más completas, con contenido de estudio.
- CÓMO SE HIZO: /tmp/cce/fix7/enr_a.py (REPL por título, Q, C) y patch13.py (mismo patrón de patch12: reemplaza l['p'], agrega preguntas con distractores equilibrados, regenera br-ddoc y CE-PUB). Verificado: las 6 copias br coinciden con su fuente, CE-PUB correcto, todo lo anterior a d-doc queda idéntico, HTML de las lecciones balanceado. No cambian índices de lecciones (el avance guardado de los clientes no se mueve).
- QUÉ FALTA: seguir la misma mejora, en este orden: esp-nat (40 cortas), esp-art (23), man-sec (16), esp-ing (16), esp-mat (15), esp-len (15), y luego ética, económicas, filosofía, tecnología, ed. física, religiosa, sociales, pra-soc. El bloque "prueba" (25 lecciones cortas sobre el concurso) se deja corto a propósito. Los conceptos sin texto literal de norma llevan n vacío.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 13:50 — Docentes, tanda E2: ciencias naturales con contenido de estudio
- QUÉ SE HIZO: en "Tu área: ciencias naturales" se reescribieron en el sitio (mismo título y posición, marcadas "nuevo") 17 lecciones cortas: 5 de la base común (tres grupos de estándares, seguridad, indagación, ideas previas, CTS y PRAE), 4 de física (cinemática con ejemplos resueltos, mapa de la disciplina con relaciones y unidades SI, leyes de Newton e ideas previas, lectura de gráficas y energía), 4 de química (mezclas, soluciones, molaridad y pH; mapa de la disciplina, mol y leyes de los gases; los tres niveles con la combustión del metano; seguridad, SGA y química verde) y 4 de biología (niveles de organización y compromisos; célula, fotosíntesis/respiración, mitosis/meiosis; selección natural, genética y regla del 10 %; educación ambiental con datos y salida de campo). Pasan de 350-800 caracteres a 2.000-3.300. Se agregan 20 preguntas de casos (aula + aplicación del saber) y 10 conceptos al glosario. El capítulo queda con 64 preguntas.
- POR QUÉ: Ariel pidió seguir con lecciones más completas, con contenido de estudio; ciencias naturales era el capítulo más corto (40 de 43 lecciones cortas).
- CÓMO SE HIZO: /tmp/cce/fix7/enr_b.py y patch14.py (mismo patrón de patch13). Normas citadas: Decreto 1743 de 1994 y Ley 1549 de 2012 (PRAE y educación ambiental), Decreto 1496 de 2018 (SGA), Ley 115 art. 14. Cálculos de los ejemplos revisados a mano. Verificado: 6 copias br al día, CE-PUB correcto, contenido anterior a d-doc idéntico, HTML balanceado, índices sin cambios.
- QUÉ FALTA: en esp-nat quedan cortas las 4 lecciones "La norma que crea tu cargo" (repetidas a propósito) y los 6 casos de "Práctica de aula". Siguen: esp-art (23), man-sec (16), esp-ing (16), esp-mat (15), esp-len (15) y las demás áreas. El contenido disciplinar se escribió sin contrastar hoy contra los PDF de estándares; cuando salga la Guía de orientación, ajustar el temario.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 14:20 — Docentes, tanda E3: educación artística con contenido de estudio
- QUÉ SE HIZO: en "Tu área: educación artística" se reescribieron en el sitio (mismo título y posición, marcadas "nuevo") 16 lecciones cortas: 4 de la base común (las tres competencias en los cuatro lenguajes, secuencia percibir-analizar-crear-mostrar-reflexionar y patrimonio, proyecto artístico frente a decorar, evaluación con rúbrica y bitácora) y 3 por cada lenguaje: música (elementos, figuras y compases, escala y acordes, familias de instrumentos, músicas por región, métodos Orff, Kodály, Dalcroze, Suzuki y Willems), danzas (cinco elementos, estructura de clase, danzas por región, vocabulario de composición, proceso de creación, inclusión), artes escénicas (elementos del hecho teatral, géneros, Stanislavski, Brecht, Boal, creación colectiva, secuencia de enseñanza, teatro foro, cuidado ético) y artes plásticas (lenguaje visual, color, composición, perspectiva, técnicas, lectura de imagen, etapas del dibujo, proyecto y bitácora). Pasan de 230-800 caracteres a 1.900-3.000. Se agregan 20 preguntas de casos y 10 conceptos. El capítulo queda con 85 preguntas.
- POR QUÉ: Ariel pidió seguir con lecciones más completas; artes era el segundo capítulo más corto (23 de 25 lecciones cortas).
- CÓMO SE HIZO: /tmp/cce/fix7/enr_c.py y patch15.py (mismo patrón). Verificado: 6 copias br al día, CE-PUB correcto, contenido anterior a d-doc idéntico, HTML balanceado, índices sin cambios.
- QUÉ FALTA: en esp-art quedan cortas las 5 lecciones "La norma que crea tu cargo" (repetidas a propósito), "Lo que te exige el manual" y dos más. Siguen: man-sec (16), esp-ing (16), esp-mat (15), esp-len (15) y las demás áreas. Contenido escrito sin contrastar hoy contra el Documento 16 del MEN.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 14:50 — Docentes, tanda E4: inglés, matemáticas y lengua castellana
- QUÉ SE HIZO: se reescribieron en el sitio (mismo título y posición, marcadas "nuevo") 18 lecciones cortas, 6 por área. Inglés: escala de la Guía 22 por grupos de grados y competencia comunicativa; principios y técnicas de aula (input comprensible, TPR, vacío de información, tareas, AICLE); referentes y niveles del MCER; enfoque comunicativo y aprendizaje basado en tareas; interlengua, fluidez/precisión y técnicas de corrección; evaluación por habilidad con rúbrica. Matemáticas: cinco pensamientos y cinco procesos con ejemplos; el error como información; referentes (Lineamientos, Estándares, DBA, Mallas, Saber, Van Hiele); contenidos por pensamiento con ejemplos resueltos; origen de los errores y obstáculos de Brousseau; evaluación con Polya y rúbrica. Lengua: cinco factores; tipologías textuales y secuencia didáctica; referentes y competencias de los Lineamientos; tres niveles de lectura, conectores, hecho y opinión; escritura como proceso y texto argumentativo; géneros, figuras literarias, literatura colombiana, medios y ética. Pasan de 190-900 caracteres a 1.900-2.900. Se agregan 18 preguntas de casos (6 por área) y 12 conceptos.
- POR QUÉ: Ariel pidió seguir con lecciones más completas.
- CÓMO SE HIZO: /tmp/cce/fix7/enr_d.py y patch16.py (patrón generalizado para varios bloques). Verificado: 6 copias br al día, CE-PUB correcto, contenido anterior a d-doc idéntico, HTML balanceado, índices sin cambios. Cálculos de los ejemplos de matemáticas revisados a mano.
- QUÉ FALTA: man-sec (16 cortas), ética, económicas, filosofía, tecnología, ed. física, religiosa, sociales, pra-soc, y los casos de "Práctica de aula" de cada área (700-1.000 caracteres). Contenido escrito sin contrastar hoy contra los PDF del MEN.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 15:10 — Directivos, tanda B3: Guía 34 nueva (Ruta de Mejoramiento Institucional, MEN 2026)
- QUÉ SE HIZO: en el capítulo de directivos (bloque fd-gd) se reescribieron las 4 lecciones de Guía 34 (mismo título y posición) y se agregaron 2 al final: "Objetivo del plan y factores críticos: urgencia, tendencia e impacto" y "Presupuesto, cronograma y seguimiento del plan: cerrar el ciclo anual". Se retiraron las 14 preguntas y 5 conceptos basados en la Guía 34 de 2008 y se pusieron 20 preguntas de casos y 7 conceptos con la versión 2026. El bloque queda con 16 lecciones y 107 preguntas.
- POR QUÉ: el MEN publicó la Guía 34 actualizada (2026). Cambios que dejaban mal lo anterior: el plan de mejoramiento ahora es ANUAL (antes "horizonte de tres años"); 15 procesos y 45 componentes (antes 93); áreas renombradas (directiva y estratégica, académica y pedagógica); procesos nuevos (acompañamiento y seguimiento académico, accesibilidad, estrategias para el bienestar y la permanencia, apoyo a la gestión de la cobertura); el plan anual tiene 7 pasos y el seguimiento 3; la priorización usa urgencia + tendencia + impacto (1 a 5).
- CÓMO SE HIZO: Ariel subió el PDF oficial a su Drive (articles-430002_recurso_3.pdf, 189 págs.). Texto extraído con pdftotext; contenido en /tmp/cce/fix7/enr_e.py (copia en /tmp/cce/privado/lecciones-directivos/, fuera del repo) y aplicación con patch17.py (patrón de patch16 + retiro de preguntas/conceptos viejos por texto). Citas textuales cortas verificadas contra el PDF. Verificado: br-ddoc igual a d-doc, CE-PUB correcto, contenido anterior a d-doc idéntico, HTML balanceado. Distribución de respuestas: posiciones 7/2/5/6; correcta más larga en 2 de 20 y más corta en 4 de 20.
- QUÉ FALTA: Guía 10 (período de prueba) y Guía del Fondo de Servicios Educativos (ya están en el Drive de Ariel); revisar que otras lecciones de directivos no citen la Guía 34 vieja (p. ej. menciones a "seguimiento académico" o "tres años" en lecciones de gestión académica/administrativa). Ariel subió además 8 PDF "articles-385321" para revisar.
- Para volver atrás: revertir este commit.

## 16 nov 2026, 15:40 — Corrección: se quitan del repo los scripts de lecciones de directivos
- QUÉ SE HIZO: se borró herramientas/lecciones-directivos/ (enr_e.py y patch17.py), que el commit a1e0e09 había subido por error. Contienen el texto de lecciones de pago y el repo es público. La cartilla.enc sigue cifrada y no cambia.
- REGLA PARA LA IA: nunca subir al repo scripts ni textos de lecciones/preguntas (enr_*.py, patch*.py de contenido). Guardarlos fuera del repo (por ejemplo /tmp/cce/privado/) o en el Drive de Ariel. El historial de git todavía conserva esos dos archivos en a1e0e09; limpiarlo requiere reescribir la historia y lo decide Ariel.
- Para volver atrás: no aplica.

## 16 nov 2026 — Menú superior más empresarial y elegante (todas las páginas)
**QUE SE HIZO:** el encabezado (menú) de todo el sitio cambia de aspecto: línea superior azul marino, fondo limpio con sombra suave, enlaces en gris azulado con subrayado dorado al pasar, botones más sobrios (Cuenta gratis azul marino, Mi cartilla con borde, Suscríbete dorado, WhatsApp con borde verde e ícono), botón de modo claro/oscuro con ícono luna/sol. Los textos y enlaces no cambian. Mismo menú en las 904 páginas.
**POR QUE:** pedido de Ariel: "más empresarial y elegante"; maqueta aprobada.
**COMO SE HIZO:** bloque CSS nuevo (CSSMENU) al final del CSS compartido que genera acceso/api.php?a=fcss (php.pak). Como ese CSS se guarda 1 año en el navegador, en sitio.pak los enlaces pasan de v=2 a v=3 para que todos vean el cambio. Probado en 9 páginas, 7 anchos, claro y oscuro: sin cortes ni desbordes.
**QUE FALTA:** nada; revisar en el celular real.
**Para volver atrás:** borrar el bloque CSSMENU de acceso/api.php y volver a v=2 (o revertir este commit).
Nota para la otra IA: el estilo de la luna va solo en button.thm (el enlace de Facebook comparte la clase .thm; no tocar esa regla).

## 16 nov 2026 — Docentes: Educación ética y valores humanos con el lineamiento 2026
**QUE SE HIZO:** en la cartilla de Docentes, bloque de Educación ética y valores humanos (esp-eti): 5 lecciones cortas reescritas y 6 lecciones nuevas (los cuatro ejes del modelo concéntrico, las 14 competencias ciudadanas y socioemocionales, progresión por niveles, evaluación formativa, marco normativo y adaptación en el PEI), 7 conceptos y 20 preguntas de caso nuevas (quedan 15 lecciones y 27 preguntas). Todo marcado como "nuevo".
**POR QUE:** el bloque era corto y no recogía los Lineamientos de formación ciudadana y desarrollo socioemocional del MEN (junio 2026), el documento más actualizado del tema.
**COMO SE HIZO:** se reescriben lecciones conservando título y posición (el progreso guardado no se mueve) y las nuevas van al final; se regeneran br-ddoc y CE-PUB. Verificado: firma, br-ddoc igual a d-doc, resto de la cartilla idéntico.
**QUE FALTA:** seguir con Ciencias Sociales (lineamiento 2026), económicas, filosofía, tecnología, ed. física y religiosa. Los scripts de lecciones NO van en este repo (contenido de pago).
**Para volver atrás:** revertir este commit (restaura cartilla.enc anterior).

## 16 nov 2026 — Portada: simulacro gratis como entrada principal y testimonios
**QUE SE HIZO:** en la portada (index.html) el botón principal del héroe pasa a "Haz el simulacro gratis" (cuenta gratis); "Ver precios" y WhatsApp quedan como enlaces secundarios. Nueva franja de confianza bajo el héroe: simulacros gratis, pago seguro con Wompi, pago único por concurso y 3 testimonios reales de clientes, sin nombre ("Aspirante · compró DIAN y Procuraduría"), con la nota "No garantizamos resultados".
**POR QUE:** auditoría del 16 nov: faltaba prueba social, la portada repartía la atención entre 11 botones y la mejor puerta de entrada (lo gratis) estaba escondida.
**COMO SE HIZO:** solo index.html dentro de sitio.pak; estilos en línea (clase m2trust, m2cta). Probado en 1440 y 390 px, claro y oscuro, sin desbordes.
**QUE FALTA:** (el retracto NO va en la portada por decisión de Ariel; solo en Términos y política) número real de aspirantes, Google Analytics (necesita ID G-), pantalla de diagnóstico al terminar el simulacro y seguimiento por correo/WhatsApp a 0, 1, 3 y 7 días.
**Para volver atrás:** revertir este commit. Nota para la otra IA: los testimonios son reales y anónimos a propósito; no agregar nombres ni inventar otros.

## 16 nov 2026 — Portada: tarjeta de pago más pequeña y buscador de cargos más amplio
**QUE SE HIZO:** en escritorio (1000 px o más) la tarjeta "Activa tu cartilla en minutos" pasa de 24 rem a 15 rem de ancho (letras más compactas, mismo contenido) y el buscador de cargos gana espacio (campo de unos 168 a 252 px, buscador de 664 a 826 px). Los desplegables ya no se cortan. En celular no cambia nada.
**POR QUE:** pedido de Ariel: la tarjeta ocupaba demasiado y dejaba el buscador apretado.
**COMO SE HIZO:** bloque <style id="m4"> al final del head de index.html. Ojo: el CSS compartido (fcss) fuerza tamaños de .hpay con !important, por eso las reglas nuevas usan html body .hero aside.hpay y !important.
**QUE FALTA:** (opcional) acortar el placeholder del campo a "Cargo, código u OPEC"; bloque "Prueba un caso" (tarjetas que voltean) pendiente de aprobación y de preguntas del banco de la cartilla.
**Para volver atrás:** borrar el bloque <style id="m4"> de index.html (o revertir este commit).

## 16 nov 2026 — Portada: secciones institucionales en tarjetas que voltean
**QUE SE HIZO:** cinco secciones de la portada pasan a tarjetas con imagen y título al frente que se voltean para mostrar el texto: Quiénes somos (aspirante), Misión visión y valores, Compromiso social (principios), Una startup nacida en Tunja y Cómo activar tu cartilla (4 pasos). 21 tarjetas con 21 íconos SVG propios. El párrafo de "Quiénes somos" baja de tamaño. Las cinco secciones suman unos 2.130 px de alto, antes unos 3.230 px. Los textos son los mismos de antes; "Precio al alcance" y el paso 2 ocupan dos columnas por su texto largo. Dos títulos de la sección de Tunja salen de sus propios párrafos y las tres etiquetas pasan a una línea de texto.
**POR QUE:** pedido de Ariel: las secciones se veían exageradas, quería tarjetas con imagen que se voltean al pasar el mouse y menos espacio en blanco.
**COMO SE HIZO:** bloque style#fx y un script de clic en el head de index.html, y markup nuevo con clase .fx (ids de sección intactos: nosotros, mision, compromiso, quienes-somos, como). El volteo por hover va en el contenedor fijo .fx (no gira) para que no parpadee; en celular se voltea al tocar; también con teclado. Probado con 42 caras (frente y reverso) en 21 anchos de 280 a 1920 px: sin desbordes de texto ni palabras partidas en escritorio. Ojo: en #compromiso el fondo es oscuro y las reglas llevan !important para que los títulos del frente se lean.
**QUE FALTA:** "Contenido de la cartilla" y "Antes de pagar, verifica" siguen con el formato anterior (pendiente si Ariel los quiere así); bloque "Prueba un caso" pendiente de aprobación y de preguntas del banco.
**Para volver atrás:** revertir este commit (restaura sitio.pak anterior).

## 16 nov 2026 — Portada: "Antes de pagar, verifica por ti mismo" con raya lateral
**QUE SE HIZO:** los cuatro temas (Empieza gratis, La norma citada, Pago único y claro, Una persona responde) pasan de cajas a texto con una raya de color a la izquierda (teal, dorado, azul y verde). La sección baja de unos 548 px a unos 370 px; la columna del pago es más ancha por su texto largo. Los textos no cambian.
**POR QUE:** pedido de Ariel: las tarjetas eran muy grandes (la del pago quedaba altísima); quería una raya en columna al lado izquierdo por tema.
**COMO SE HIZO:** solo se cambió el CSS del bloque .trb en index.html (border-left de 4px con --k por columna; grid 1fr 1fr 2fr 1fr desde 1000 px).
**QUE FALTA:** "Contenido de la cartilla" sigue con el formato anterior (se ofreció usar la misma raya); bloque "Prueba un caso" pendiente.
**Para volver atrás:** revertir este commit.

## 2026-11-16 · Portada con secciones alternadas y menu azul oscuro
- Portada: inicio (buscador) en blanco; secciones alternadas blanco / color degradado por tema (azul, verde azulado, indigo); precio en blanco.
- Menu superior en todas las paginas: azul oscuro unico, logo en bloque blanco desde el borde izquierdo, separacion pareja entre enlaces e iconos (CSS en api.php fcss, bloque CSSMENU; enlaces fcss pasan a v=4).

## 2026-11-16 · Corrige parpadeo del enlace "Saltar al contenido" al recargar
**QUE SE HIZO:** en 4 paginas (inicio, procuraduria, docentes, corporaciones autonomas) el enlace a la hoja de estilos compartida estaba en el body, despues del enlace "Saltar al contenido"; se movio al final del head (mismo orden de cascada).
**POR QUE:** el navegador pintaba un instante el enlace sin estilo antes de cargar la hoja.
**Para volver atras:** revertir este commit.

## 2026-11-16 · Procuraduria y DIAN con el mismo diseno de la portada
**QUE SE HIZO:** paginas procuraduria.html y dian.html: secciones alternadas blanco/color por tema (azul, verde azulado, indigo), "Como activar" como tarjetas que voltean; inicio claro en todas las paginas con hero (CSS compartido en api.php, bloque CSSMENU; fcss pasa a v=5). La pagina del quiz y su tarjeta se mantienen legibles.
**POR QUE:** pedido de Ariel: que todo el sitio quede igual y elegante.
**QUE FALTA:** paginas de cargos (691), concursos (180), guias (33) y legales conservan su diseno con el menu nuevo.
**Para volver atras:** revertir este commit.

## 2026-11-16 · Rocky busca cargos igual que las barras de busqueda
**QUE SE HIZO:** en acceso/chat_core.php (chat de la pagina y WhatsApp) Rocky ahora recibe, para cada mensaje con un numero o codigo, un bloque "RESULTADOS DE LA BUSQUEDA" con la misma logica de las barras del sitio: convocatoria/empleo de la Procuraduria (234-2026, "empleo 234"), OPEC de CAR y Docentes (basta una parte del numero), codigos (3PU-17) y numeros que aparecen en cargos DIAN/Procuraduria. Se agrego al indice de Rocky los 690 cargos DIAN/Procuraduria y 3.692 OPEC (CAR y Docentes) con nivel, vacantes y precio. Si no hay coincidencias, el bloque se lo dice y Rocky pide el nombre del cargo y la entidad o pasa a una persona. El prompt explica los formatos de busqueda.
**POR QUE:** Ariel probo "2000" y "234-2026" y Rocky no encontro el cargo (el indice anterior no tenia empleos ni OPEC).
**NOTA:** "2000" no existe como OPEC, codigo ni empleo en la lista; la barra del sitio tampoco lo encuentra. "234-2026" es el Empleo 234 de la Procuraduria (Sustanciador 4SU-11, tecnico, $45.000).
**QUE FALTA:** los cargos DIAN solo se encuentran por nombre/codigo (Cod. 101) y no por numero de convocatoria.
**Para volver atras:** revertir este commit (restaura php.pak anterior).

## 2026-11-16 · Concurso CAR (y paginas de concurso): inicio mas ancho y buscador amplio
**QUE SE HIZO:** en las paginas de concurso (CAR, docentes, Procuraduria, DIAN) el inicio ocupa todo su ancho: el buscador de cargos es mas ancho (el campo de texto pasa de ~106 px a ~300 px) y el texto ya no queda pegado a la izquierda (CSS compartido; fcss v=6).
**POR QUE:** en la pagina CAR el inicio reservaba una columna vacia para la tarjeta de pago que ya se muestra a un lado.
**Para volver atras:** revertir este commit.

## 16 nov 2026 - sitio.pak (Google Analytics 4 con consentimiento)
QUE SE HIZO: se creó la propiedad GA4 "Concursos del Estado" (flujo web www.concursosdelestado.com, ID de medición G-6ZR7H6EC6M, cuenta armandoavilacely@gmail.com) y se instaló gtag en todas las páginas, solo después de aceptar cookies (dentro de la función px() del aviso de cookies, junto al píxel de Meta). No carga en /admin. La política de privacidad (sección 6 y párrafo de píxeles) ahora menciona Google Analytics.
POR QUE: Ariel pidió configurar Google Analytics.
COMO SE HIZO: reemplazo exacto tras fbq('track','PageView') en las páginas con el aviso; anonymize_ip activado.
QUE FALTA: GA tarda hasta 48 h en mostrar datos; verificar en Informes > Tiempo real tras aceptar cookies; la cartilla (cartilla.enc) no lleva gtag.

## 16 nov 2026 - sitio.pak (Analytics: eventos del embudo)
QUE SE HIZO: los eventos propios del sitio (wa, sub, precio, ebook, cargo, entrar, guia, quiz) ahora también se envían a Google Analytics 4 con los nombres whatsapp_click, generate_lead, view_pricing, ebook_click, cargo_click, login_click, guia_click, quiz_start. Solo si el visitante aceptó cookies (gtag existe).
POR QUE: medir el embudo (visita, precio, WhatsApp, suscripción) para el plan de marketing 360 que pidió Ariel.
COMO SE HIZO: función ev() del script /*visitas*/ ampliada con un mapa GM; 904 páginas.
QUE FALTA: en GA4 (Administrar > Eventos) marcar generate_lead y whatsapp_click como "evento clave" cuando aparezcan; precio visible en la portada ("Desde $40.000 ... hasta $55.000") no coincide con la escala 35/40/45/50 mil decidida: revisar antes de agregar esquema Offer. Siguientes etapas propuestas: ventana de salida con ebook, secuencia de correos por concurso, esquema Course/Offer, contenidos SEO.

## 16 nov 2026 - sitio.pak (ventana de salida con ebook gratis)
QUE SE HIZO: ventana "Antes de irte: ebook gratis" en computador (puntero fino y ancho >= 900 px): aparece una sola vez por sesión cuando el mouse sale por arriba de la página, pasados 15 s y nunca encima del aviso de cookies. Las páginas de Docentes ofrecen el ebook docente; las demás, el de Procuraduría. Se cierra con Escape, la X o "No, gracias". Eventos GA4: exit_offer_view y exit_offer_click.
POR QUE: captar leads de visitantes que se van (plan de marketing 360 de Ariel). No sale en /admin, /acceso, pagar, privacidad, términos, páginas de ebook ni 404; no aparece en celular.
COMO SE HIZO: <script id="ce-exit"> antes del script /*visitas*/ en 904 páginas (fuente /tmp/cce/fix9/mkt.js). Probado con Playwright (abre y cierra con Escape).
QUE FALTA: medir exit_offer_click vs exit_offer_view en GA4; si molesta, quitar el script con id ce-exit. Barra con fecha de prueba y secuencia de correos pendientes.

## 16 nov 2026 - sitio.pak + php.pak (buscadores más grandes, fcss v=7)
QUE SE HIZO: en computador (>= 861 px) el buscador de cargos de la portada y de los concursos (DIAN, Procuraduría, CAR, Docentes) ocupa una fila completa (antes ~300 px, ahora 800-900 px) y los filtros van debajo; en /concursos el buscador ocupa todo el ancho; en pagar el campo "Verifica tu nivel" va a ancho completo. Celular no cambia.
POR QUE: Ariel pidió que ninguna barra de búsqueda sea pequeña.
COMO SE HIZO: reglas nuevas al final del bloque CSSMENU de acceso/api.php (?a=fcss) y enlace subido a v=7 en todas las páginas.
QUE FALTA: probar en el sitio publicado #mnQ (buscador del menú), #dpEmpQ (docentes) y la búsqueda de glosario; la cartilla (cartilla.enc) no se tocó.

## 16 nov 2026 - sitio.pak + php.pak (Rocky: el índice de cargos sale de chat_core.php a un archivo aparte)
QUE SE HIZO: Rocky seguía sin encontrar «234-2026» ni «Sustanciador 4SU-11» en el sitio publicado (probado con el chat real). El índice de cargos (386 KB) se movió de chat_core.php (que había pasado de 311 KB a 704 KB) al archivo rocky-idx.json en la raíz del sitio; ce_bot_idx() ahora lo lee con dirname(__DIR__).'/rocky-idx.json'. chat_core.php vuelve a ~314 KB.
POR QUE: sospecha: el actualizador del servidor no estaba instalando el chat_core.php de 704 KB (el resto de acceso/api.php sí se actualizó); no se pudo confirmar sin ver el servidor.
COMO SE HIZO: mismo contenido del índice, ahora en site/rocky-idx.json (sitio.pak) y chat_core_v2.php (php.pak). Probado en local con las mismas consultas.
QUE FALTA: verificar en el chat real «234-2026» y que /rocky-idx.json se sirva (si el actualizador no instala .json, usar otra extensión o ce_data). Si sigue fallando, mirar ce_data/update.log en el servidor.

## 16 nov 2026 - php.pak (Rocky: el índice vuelve dentro de chat_core.php, comprimido)
QUE SE HIZO: rocky-idx.json no se podía leer desde PHP en el servidor (el chat decía "no encuentro coincidencias" para «234-2026»). El índice de cargos va ahora dentro de chat_core.php, comprimido con gzcompress y base64 (47 KB; el archivo queda en 361 KB). ce_bot_idx() lo descomprime. rocky-idx.json queda sin uso (el servidor lo bloquea con 403); se puede borrar de sitio.pak.
POR QUE: pruebas contra el chat real (POST a /acceso/chat.php con ok=1): el servidor tarda unos 8 a 10 minutos en instalar los cambios de php.pak.
COMO SE HIZO: mismo índice; verificado en local con las mismas consultas.
QUE FALTA: probar de nuevo «234-2026», «2000» y «246054» en el chat real cuando el servidor instale este paquete.

## 17 nov 2026 - sitio.pak (espacio del canal de WhatsApp en todas las páginas)
QUE SE HIZO: en el pie de las 904 páginas con footer (todas las públicas) hay una tarjeta "Únete a nuestro canal de WhatsApp" con el botón "Unirme al canal" (https://whatsapp.com/channel/0029VbECnRe8qJ02MemQ2246, se abre en pestaña nueva) y un enlace "Canal de WhatsApp" en la fila de enlaces del pie. Evento GA4 channel_click al pulsar el botón (solo si hay consentimiento).
POR QUE: Ariel pidió un espacio para el canal de WhatsApp en todas las páginas de la web.
COMO SE HIZO: bloque <div class="chn" id="canalwa"> al inicio de footer .fi, CSS al final del <style> de footer.cefoot, reemplazo exacto en cada página (probado en escritorio y celular, sin desbordes).
QUE FALTA: no se tocó la cartilla (cartilla.enc) ni el panel de acceso (sin footer). Si se agrega otra variante de footer, copiar el bloque #canalwa.

## 17 nov 2026 - sitio.pak (noticia DIAN 2676: resultados el 20 de noviembre y reclamaciones del 23 al 27)
QUE SE HIZO: nueva noticia guias/noticia-dian-2676-resultados-20-noviembre-reclamaciones (NewsArticle, tarjeta social og propia, botones de compartir con resumen + "✍️ concursosdelestado.com"). Es la noticia principal de /guias/noticias-concursos. La nota del 16 de nov lleva aviso de actualización enlazando a la nueva. Sitemap actualizado.
POR QUE: aviso oficial de la CNSC y la Fundación Universitaria del Área Andina (publicado el 12 de nov 2026): resultados de la prueba escrita el 20 de noviembre; reclamaciones solo por SIMO del 23 al 27 de noviembre hasta las 23:59. El texto original traía erratas ("2667", "2025"); se usó 2676 y 2026.
COMO SE HIZO: /tmp/cce/fix9/pack26.py (pack2 con archivos extra).
QUE FALTA: fecha de respuesta a reclamaciones (la CNSC la informará); actualizar el 20 de noviembre con los resultados.

## 17 nov 2026 - php.pak (bot de WhatsApp: enlaces con https y respuestas más cortas)
QUE SE HIZO: en acceso/chat_core.php el enlace de privacidad del prompt pasa de "www.concursosdelestado.com/privacidad" a "https://www.concursosdelestado.com/privacidad.html"; y en las reglas del canal WhatsApp se agregan: enlaces siempre con https://, respuesta corta sin repetir datos ya dados, un solo enlace principal por mensaje, sin rayas largas.
POR QUE: en una conversación real el bot mandó http://www.concursosdelestado.com/privacidad (WhatsApp completa con http los www sin esquema) y un mensaje largo cortado con "Leer más" que escondía la pregunta por el correo.
COMO SE HIZO: reemplazo exacto en chat_core.php (pack27.py); php -l y chat_prompt('wa') verificados en local.
QUE FALTA: si la respuesta del screenshot vino de la IA de WhatsApp Business (etiqueta "IA") y no de este bot, hay que ajustar sus instrucciones en la app de WhatsApp Business.

## 18 nov 2026, 19:00 — Cartilla ESE 2 (Empresas Sociales del Estado), nivel asistencial, solo para revisión del administrador
- Nuevo concurso "ESE" con el mismo entorno de CAR y Procuraduría: 475 OPEC asistenciales, ficha del manual de funciones, temas ordenados por la OPEC elegida, 13 capítulos (prueba + 12 de salud), quiz, simulacro y fichas.
- Servidor (php.pak): acceso por código `ese-asi` / `ese-tec` / `ese-pro` / `ese-todos`; módulos s-ese y d-ese servidos solo a quien los pagó; avance sincronizado por código (claves `ese-env-ese-*-v1`); entrada en Mi panel; precios 40.000 / 45.000 / 50.000.
- Aún sin página pública, sin enlace en el sitio ni pago en línea: solo el administrador ve la tarjeta ESE en el selector.
- Pendiente: capítulos de segunda ola, niveles técnico y profesional, página pública y pago.
- Para volver atrás: revertir este commit.

## 18 nov 2026, 20:20 — cartilla.enc (CAR, tanda 1: simulacro en casos por funciones; cambia el motor s-car)
QUE SE HIZO
- CAR: 8 casos nuevos de 3 preguntas (24 preguntas, 3 opciones, etiqueta NUEVO), escritos con funciones reales de las ofertas OPEC y la misión de la CAR. Cada caso quedó dentro de su capítulo temático: ambiental (Ley 1333 flagrancia; visitas técnicas Ley 99), contratacion (supervisión Ley 1474), mipg (peticiones Ley 1437 art. 14), documental (archivos de gestión; entrega por traslado, Ley 594), transparencia (Ley 1712), institucional (misión, Ley 99 art. 31).
- Lección nueva en "prueba": "Las funciones que más se repiten en la oferta de las CAR" (tabla con el número de empleos por función).
- Motor s-car: el simulacro con cronómetro usa solo preguntas con sim:1, por casos completos, de los capítulos que prio() marca para el empleo del cliente (primero A, luego M). Muestra "Caso · pregunta 1 de 3". Las preguntas sim no salen en fichas. Soporta NUEVO en lecciones, preguntas y capítulos. Filtro de nivel por pregunta (campo nv). Al cambiar de convocatoria se reconstruye.
POR QUE
- Claudia pidió que el simulacro de todos los concursos sea solo sobre funciones del empleo y misionalidad, en casos de 3 preguntas, con el mismo sistema de DIAN y Procuraduría: los casos viven en su capítulo y se ven según la ruta del empleo.
COMO SE HIZO
- Parche sobre la cartilla.enc publicada: inserción de texto en d-car (NO re-serializar: mezcla escapes) con comprobación de igualdad contra el JSON original; regeneradas br-car y br-dcar y CE-PUB (regla: sin copia br los clientes no reciben el cambio). Probado en celular con 5 empleos, sin errores.
INSTRUCCIONES PARA OTRA IA
- No muevas los casos de capítulo: el simulacro depende de que cada caso esté en el capítulo de su tema. Para añadir casos: agrégalos a b.preguntas del capítulo con caso, sim:1, nuevo:true y nv si es de un nivel. Si editas s-car o d-car, regenera su br-* y CE-PUB.
QUE FALTA
- Pocos casos: algunos empleos profesionales quedan con 2 casos (6 preguntas). Tanda 2: más casos en ambiental, biodiversidad, residuos-aire, planeación, talento humano, TIC y SST; lecciones de los 5 capítulos sin ellas; preguntas de 4 a 3 opciones; avance en servidor; plan de estudio con el aplazamiento.

## 18 nov 2026, 20:45 — sitio.pak (página del concurso CAR: datos de la CNSC, simulacro gratis de 30 y fecha de actualización)
QUE SE HIZO
- concursos/corporaciones-autonomas-regionales.html: "Última actualización: 18 de noviembre de 2026" (visible) y dateModified del JSON-LD; sitemap lastmod de esa página.
- Datos tomados del micrositio oficial de la CNSC (avisos del 8 y 16 de septiembre): OPEC publicada el 8 sept con 1.383 empleos y 1.832 vacantes (se deja también el 1.389 de SIMO al 20 oct); derechos de participación 2026 $87.550 profesional y $58.400 técnico y asistencial; el aplazamiento rige hasta que se levanten las medidas del Decreto Legislativo 1384, vigencia hasta el 31 dic 2026; sin nueva fecha de inscripción; Guía de Orientación sin publicar (sección Guías vacía).
- La sección "Evaluación de muestra: diez preguntas" pasa a "Simulacro gratis: 30 preguntas de CAR" con botón a /acceso/?registro=1&c=car (el catálogo gratis ya dice 30 preguntas); se corrige también la pregunta frecuente y su JSON-LD. El contenedor #qcard queda oculto porque el script de la página lo usa.
- "Qué incluye" suma Simulacro en casos, Mi cargo y Plan de estudio. Sección nueva "Cómo practicas la prueba funcional en la cartilla" (casos de 3 preguntas, funciones del empleo, razón de cada respuesta).
POR QUE
- Claudia pidió revisar la página de CAR contra la CNSC, ofrecer el simulacro gratis de 30 (no 10 preguntas), reflejar lo nuevo de la cartilla (tanda 1 CAR) y mostrar la fecha de la última actualización.
COMO SE HIZO
- Parche sobre el sitio.pak vigente (/tmp/work/car/pg/edit.py, reemplazos exactos con asserts), solo cambian esa página y sitemap.xml; paquete firmado con HMAC (site) y verificado. Probado en celular (400 px) sin desbordes ni errores.
QUE FALTA
- Las páginas de DIAN y Procuraduría siguen con "diez preguntas" de muestra; llevan la misma regla del simulacro gratis. La imagen/maqueta no se mostró antes (cambio de texto y una sección). Si la CNSC publica nueva fecha de inscripción o la Guía de Orientación, actualizar aquí.

## 18 nov 2026, 21:10 — cartilla.enc (CAR, tanda 2: 15 casos nuevos para el simulacro)
QUE SE HIZO
- CAR: 15 casos nuevos de 3 preguntas (45 preguntas, 3 opciones, etiqueta NUEVO, sim:1) en los capítulos de su tema: control-interno, transparencia, planeacion, contratacion, documental, participacion, gobierno-digital, ambiental-fondo, biodiversidad, residuos-aire, riesgo-clima, mipg y ambiental. Los casos de normas citan articulos reales (Ley 87, 1437, 1474, 1712, 152, 80, 1150, 594, 1757, 1581); los ambientales se apoyan en las lecciones de la cartilla.
- Opciones balanceadas en longitud (maximo/minimo <= 1,45) para que la correcta no sea la mas larga.
- Sin cambios de motor: solo datos d-car (br-dcar y CE-PUB regenerados).
POR QUE
- En la tanda 1 algunos empleos quedaban con 6 preguntas en el simulacro; Claudia pidio llegar a 10 o mas casos por empleo con el mismo sistema de DIAN/Procuraduria.
COMO SE HIZO
- Parche sobre la cartilla.enc publicada (/tmp/work/car/t2/apply2.py): insercion de texto en d-car con put()/arr_end y comprobacion de igualdad contra el JSON original. Probado con 36 empleos reales de la OPEC a 400 px, sin errores.
INSTRUCCIONES PARA OTRA IA
- Igual que la tanda 1: no muevas los casos de capitulo ni re-serialices d-car; tras editar regenera br-dcar y CE-PUB.
QUE FALTA
- Con la tanda 2 el simulacro trae hasta 15 preguntas; algunos empleos (profesional administrativo/juridico, asistencial de contratacion y talento humano) quedan con 9. Falta tanda 3 en capitulos juridico, administrativo y asistencial.

## 18 nov 2026, 22:00 — cartilla.enc (CAR, tanda 3: 6 casos mas para el simulacro)
QUE SE HIZO
- CAR: 6 casos nuevos de 3 preguntas (18 preguntas, 3 opciones, NUEVO, sim:1) en los capitulos disciplinario, talento-humano, transparencia (terminos de peticiones), sst, contratacion (supervision, Ley 1474) y participacion (terminos de tutela, Decreto 2591). Solo datos d-car; br-dcar y CE-PUB regenerados.
POR QUE
- Cuatro perfiles (profesional administrativo y juridico, asistencial de contratacion y de talento humano) quedaban con 9 preguntas en el simulacro.
COMO SE HIZO
- Igual que la tanda 2 (/tmp/work/car/t2/apply3.py): insercion de texto con put()/arr_end y comprobacion de igualdad. Los capitulos n-* no existen en d-car (solo en las listas de niveles): los casos van en capitulos reales. Probado con 36 empleos a 400 px: entre 12 y 15 preguntas, sin errores.
INSTRUCCIONES PARA OTRA IA
- No muevas los casos de capitulo ni re-serialices d-car; tras editar regenera br-dcar y CE-PUB.
QUE FALTA
- Cotejar con los textos las normas citadas de memoria (Decretos 1083/2015, 1045/1978, 2591/1991, Ley 1755/2015, Res. 1401/2007). El simulacro muestra maximo 15 preguntas.

## 18 nov 2026, 22:15 — php.pak + cartilla.enc (admin: simulacros y cursos gratis que hizo cada cuenta gratuita)
QUE SE HIZO
- php.pak (acceso/lib.php, op crm_actividad): ademas de 'act' devuelve 'gr': por cada cuenta con accesos_admin[fp].gr, la lista de {s slug, n nombre del catalogo gratis, a abrio, f/k veces terminado, p mejor %, t ultimo}. 'act' no cambia (crm_nivel_auto sigue igual).
- cartilla.enc (panel admin, llenarAct): debajo del cargo muestra "🧪 <simulacro>: terminó N veces · mejor X %" o "lo abrió, sin terminar" (hasta 4 lineas). Si la cuenta solo tiene simulacros no sale "Aún no ha elegido cargo". Variable GRA (GR ya existe en ese script).
POR QUE
- Claudia necesita saber, en la fila de cada codigo gratuito del admin, que simulacros hicieron los clientes.
COMO SE HIZO
- Parche de texto sobre lib.php dentro de php.pak (firma 'php', magic CP1) y sobre el panel de cartilla.enc con asserts de reemplazo unico; CE-PUB recalculado. JS verificado con node --check; sin prueba con datos reales.
INSTRUCCIONES PARA OTRA IA
- Los datos vienen de ce_gratis_visto (la pagina gratis avisa abre/fin con el % del simulacro). Solo se guarda mejor % y numero de terminaciones, no cada intento.
QUE FALTA
- Historial por intento (fecha y nota) si Claudia lo pide: guardarlo en accesos_admin[fp].gr[slug].h.

## 18 nov 2026, 22:20 — cartilla.enc (admin: ESE en la ventana "Concursos activos")
QUE SE HIZO
- Panel admin, accion cc ("Concursos activos"): la lista OP suma ESE · asistencial, técnico y profesional (ese-asi, ese-tec, ese-pro). PC/FC/CL, CONCS, el selector de crear códigos y ce_niv_concursos ya soportaban ese-*; solo faltaba la lista de la ventana.
POR QUE
- Claudia vio que al administrar un usuario no se podia marcar ESE como concurso pagado.
COMO SE HIZO
- Reemplazo unico con assert sobre la cartilla.enc publicada; CE-PUB recalculado; JS con node --check.
QUE FALTA
- Probar con una cuenta real. El curso de concejales aun no es un concurso del sistema.

## 18 nov 2026, 22:30 — php.pak + cartilla.enc (admin: seccion "Avance y animo" de los clientes)
QUE SE HIZO
- php.pak (acceso/lib.php): op nueva crm_avance. Por cada cliente de pago activo (no gratis, no fusionado) devuelve, por concurso (dian, pgn, car, ese, doc): temas hechos/total, % (misma formula del panel del cliente: plan2676-resumen + temas), simulacros y mejor %, ultima actividad (t de progreso), nivel; ademas minutos de estudio de 7 dias (ce_tiempo_de), visitas e ingreso. Solo lectura.
- cartilla.enc (panel admin): funcion avanceCli, SEC.avc y menu Clientes → "📈 Avance y ánimo". Tabla con filtros Estancados (7+ dias sin estudiar) / Sin empezar / Avanzando / Todos, busqueda y marcas. Redactor con 3 plantillas (tuteo, "Hola {nombre}, te escribo de Concursos del Estado...") y marcadores {nombre} {concurso} {avance} {lecciones} {dias}; vista previa (msg_previa), prueba (msg_enviar prueba) y envio por tandas por msg_enviar con lista (no comercial: respeta bajas, limite diario y tanda).
POR QUE
- Claudia necesita ver el avance de los clientes en sus cursos para animarlos por correo a que avancen.
COMO SE HIZO
- Parche de texto sobre lib.php en php.pak (firma 'php', CP1) y sobre el panel de cartilla.enc con asserts de reemplazo unico; CE-PUB recalculado. JS con node --check y prueba en navegador con servidor simulado (filtros, marcas, items enviados, plantillas). No probado con datos reales.
INSTRUCCIONES PARA OTRA IA
- No se tocan las plantillas del email marketing existente; esta seccion usa la via de lista de msg_enviar. El remitente es el de smtp.json (se muestra en pantalla); la preferencia es envios@concursosdelestado.com.
QUE FALTA
- Revisar vista previa y enviar prueba antes del primer envio masivo. Posible: historial de correos de animo por cliente para no repetir en pocos dias, y envio programado.

## 18 nov 2026, 22:40 — php.pak + cartilla.enc (ranking anonimo por concurso y nivel; textos "se guarda en tu cuenta")
QUE SE HIZO
- php.pak (acceso/lib.php): ce_rank_def/ce_rank_pct/ce_rank_tabla/ce_rank_de. Para cada cliente de pago activo con avance (>=1 leccion) calcula el % por concurso (dian, pgn, car, ese, doc) con la misma formula del panel (plan2676-resumen + temas) y agrupa por concurso|nivel (accesos_admin.niveles). Tabla en cache 10 min (ce_data/ranking.json); el % del propio cliente se calcula al momento. Minimo CE_RANK_MIN=20 aspirantes con avance: si hay menos, estado "pronto". Cambio semanal guardado en accesos_admin[fp].rk[concurso] {p,t,d}. Nunca se devuelven nombres ni codigos de otros.
- php.pak (acceso/api.php): ops de cliente rank, rank_off y rank_on (accesos_admin[fp].rk_off; excluye del ranking y oculta el puesto; borra el cache).
- php.pak (panel Mi panel, barra .cb): chip #cbk "Puesto P de N · concurso nivel · X % superior ▲d" y popover #rkp (promedio del grupo, lecciones para superar, enlace "No quiero aparecer"/"Volver a aparecer"). Se pinta con textContent.
- cartilla.enc: textos que decian "se guarda en este navegador" pasan a "se guarda en tu cuenta" (DIAN, Procuraduria, CAR, ESE, Docentes, plan de estudio, correo de acceso); br-dian/br-pgn/br-car regenerados y CE-PUB recalculado. Se dejo "el codigo queda guardado en este navegador" (es cierto).
POR QUE
- Claudia quiere que cada cliente vea su posicion anonima frente a otros aspirantes de SU concurso para motivarlos, y exige que el avance de todos los concursos este en el servidor (ya se sincroniza por codigo con op sync; la lista blanca incluye los cinco concursos y plan2676-*).
COMO SE HIZO
- Parches de texto con asserts sobre lib.php/api.php dentro de php.pak (firma 'php', CP1) y sobre cartilla.enc. Logica PHP probada con 25 aspirantes simulados (puesto, off, gratis=nada) y JS del chip con node --check; cartilla cargada sin errores. No probado con clientes reales.
INSTRUCCIONES PARA OTRA IA
- El ranking solo usa avance en servidor (progreso). Si se agrega un concurso nuevo: sumarlo a ce_rank_def, a la lista blanca de claves de op sync (api.php) y al regex del chip (rank() en la barra), y asegurar que su cartilla escribe plan2676-resumen {d,n}.
- Abogados (examen de Estado) aun no guarda avance por lecciones: no entra al ranking.
QUE FALTA
- Agregar a la politica de privacidad una linea sobre el ranking anonimo (usa avance de estudio); Claudia debe aprobar la redaccion.
- Revisar con clientes reales que el chip se vea bien en celular y que el grupo minimo de 20 sea el adecuado.

## 18 nov 2026, 22:50 — cartilla.enc + sitio.pak (filtro por concurso en Avance y animo; politica de privacidad con avance y ranking)
QUE SE HIZO
- cartilla.enc (panel admin, avanceCli): desplegable "Todos los concursos" en Avance y animo. Al elegir un concurso solo salen los clientes de ese concurso; los grupos Estancados/Sin empezar/Avanzando se recalculan con la actividad de ese concurso (no la general) y los correos usan el % y las lecciones de ese concurso. Probado en navegador con servidor simulado.
- sitio.pak (privacidad.html): se agrega el avance de estudio a "Que datos tratamos" y, en "Para que los usamos", guardar el avance, escribir para animar y mostrar un ranking anonimo (sin nombre ni codigo, con opcion de salirse). Fecha "Ultima actualizacion: 18 de noviembre de 2026".
POR QUE
- Claudia necesita filtrar por concurso al animar clientes; y el ranking anonimo usa el avance de estudio, por lo que la politica debe decirlo (Ley 1581).
COMO SE HIZO
- Reemplazos exactos con asserts sobre la cartilla.enc y el sitio.pak vigentes (firma 'site'); CE-PUB recalculado.
INSTRUCCIONES PARA OTRA IA
- Si se cambia el ranking o se guardan mas datos de estudio, actualizar privacidad.html.
QUE FALTA
- Nada nuevo; ver pendientes de la entrada del ranking (probar con clientes reales).

## 2026-11-18 · Ranking y avance en todos los concursos (Abogados)
- Qué: el curso de Abogados (Examen de Estado) ahora guarda su avance en el servidor (clave ce_abog_v1, entra al sync permitido) y participa en el ranking anónimo y en "Avance y ánimo".
- Por qué: el ranking y el avance debían aparecer a todos los concursantes de todos los concursos y cargos; Abogados era el único que guardaba solo en el navegador.
- Detalle: porcentaje = lecciones hechas / total (_n); chip del panel incluye abog; al abrir el curso se recupera lo guardado en la cuenta.

## 2026-11-18 · Panel: CAR/ESE/Docentes abrian el selector "Elige tu cartilla"
- Qué: la cartilla ahora respeta la ruta (#/car-..., #/ese-..., #/doc-...) que manda "Abrir curso" del panel tambien en cuentas que combinan concursos (antes solo si la cuenta no tenia DIAN/PGN); el boton de ESE ahora manda su ruta.
- Regla: solo se abre el nivel que el cliente pago (se toma de sus niveles); si pide un nivel que no tiene, abre el suyo. Nada se muestra sin pago de ese concurso y nivel.
- Por qué: con DIAN/PGN + CAR/ESE el cliente veia el selector en vez de su curso.

## 2026-11-18 · Ranking sin minimo y vista previa del administrador
- Qué: CE_RANK_MIN pasa de 20 a 1 (el puesto sale desde el primer aspirante con avance, siempre anonimo); el admin ve el chip del ranking en cada concurso (vista de ejemplo con el tamano real del grupo).
- Por qué: Claudia pidio que el ranking aparezca aunque no haya 20 personas; como admin no veia nada porque la operacion solo respondia a clientes con codigo.

## 2026-11-18 · Admin, tanda 1: menu nuevo en la barra azul
- Que: el menu del admin pasa de barra lateral (7 grupos) a la misma barra azul de arriba con 5 grupos: Hoy, Clientes, Ventas, Comunicacion y Sistema. Cada grupo abre su lista debajo del boton. Se agrega el buscador "Buscar pantalla". En celular se conserva la barra inferior (ahora con 5 botones).
- Orden: Clientes (Codigos, Avance y animo, Respuestas, Revision y respaldo); Ventas (Embudo, Pagos, Contabilidad); Comunicacion (Email marketing, Marketing, Publicidad, Anuncios); Sistema (Estadisticas, Pegar datos, Base de datos, Migracion, Cumplimiento normativo, Entornos de prueba).
- Por que: ordenar el panel y que se vea mas serio. Solo cambia el lugar de los botones: las 18 pantallas existentes siguen llamando a las mismas funciones.
- Verificacion: se abrio cada uno de los 18 enlaces del menu y el buscador en una prueba; el resto del archivo es identico al publicado. Los contadores se conservan en Clientes (por vencer) y Ventas (seguimientos).
- Pendiente (tandas siguientes): rediseno de pantallas de Clientes/Ventas y luego Comunicacion/Sistema; pantalla Marketing con decisiones; seguimiento por campana (utm_campaign).

## 2026-11-18 · Admin, tanda 2: tema sobrio
- Que: nueva apariencia de todo el panel de administracion (tablas con encabezado en mayuscula pequena, tarjetas de cifras, botones con borde fino y boton principal azul oscuro, etiquetas cuadradas, titulos). Solo CSS dentro de .acc-ov; no toca la pagina del cliente.
- Por que: darle al panel una imagen mas seria, como en las maquetas aprobadas.
- No cambia funciones ni datos. El resto del archivo es identico al publicado (verificado).
- Pendiente: Codigos con pestanas por estado, menu por fila y ficha lateral (conservando correo, celular y vencimiento editables); pantalla Marketing con decisiones; seguimiento por campana.

## 2026-11-19 · ESE 2: contenido de nivel tecnico y profesional (aun NO a la venta)
- Que: se agregan 10 capitulos (ctr contratacion, ppto presupuesto y tesoreria, cont contabilidad y cartera, th talento humano, mipg planeacion y control interno, jur asuntos juridicos, med medicina general, esp atencion especializada, enfp enfermeria profesional, odop odontologia) y los mapas de 182 empleos tecnicos y 560 profesionales. Los 1.217 empleos quedan en la cartilla.
- Arreglo: la lista de capitulos del nivel (LST en ESEAPP) tenia solo 13; ahora trae todos, asi que el asistencial tambien ve bioseg, alm, conf, sis, equipo, red, lab, odont, dx, serv, cita y los n-*.
- Sigue en venta SOLO asistencial: wompi.php, pagar.html, index.html, pagina ese-2 y bot no se tocaron. Los niveles se siguen limitando por plan (ese-asi) en el cliente.
- Instruccion para la otra IA: no abrir tec/pro a la venta hasta que Ariel lo ordene. Cuando lo haga: wp_precio en wompi.php (subida manual), pagar.html (OPT/precio/CG), index (ESEC/ESED), pagina ese-2 y chat_core; lib.php ya tiene ese-tec 45k y ese-pro 50k.
- Pendiente de verificar (marcado "A verificar" en los capitulos): datos legales listados por cada capitulo.

## 2026-11-19 · ESE 2: tecnico y profesional listos en sitio, pagar, inicio y bot (falta wompi.php)
- Que: la pagina /concursos/ese-2, el buscador del inicio y pagar.html ahora buscan los 1.217 empleos de los tres niveles; precios 40.000 asistencial, 45.000 tecnico y 50.000 profesional (en pagar.html, inicio y pagina). El bot (chat_core.php) ya ofrece los tres niveles.
- IMPORTANTE para la otra IA: wompi.php (subida manual, no esta en el repo) todavia cobra solo asistencial para ese; Ariel lo sube al final. Hasta entonces el pago en linea de tec/pro no funciona (lib.php ya trae ese-tec 45k y ese-pro 50k).
- No tocar los precios de ESE sin avisar: la subida de +$10.000 del 21 de noviembre sigue pendiente y aplica tambien a estos niveles.

## 2026-11-19 · ESE 2: capitulos tecnico/profesional sin avisos "A verificar"
- Que: se resolvieron los avisos de los 10 capitulos nuevos con fuentes y se corrigieron normas (pension 16% y Ley 2381, paternidad Ley 2114, MIPRES Res. 1816 de 2026, caducidad de repeticion 5 anos Ley 2195, Res. 1732 revocada por la 2080 de 2026, Res. 948 de 2026 RIPS, Res. 347 de 2025 CGN).
- Pendiente: quedan avisos "A verificar" en los capitulos del nivel asistencial (cap/*.json); wompi.php sigue pendiente.

## 2026-11-19 · ESE 2: capitulos del nivel asistencial sin avisos "A verificar"
- Que: se resolvieron los avisos de los 23 capitulos asistenciales; ya no queda ninguno en la cartilla ESE. Correcciones de fondo: historia clinica se conserva 15 anos (Res. 839 de 2017, antes decia 20), Decreto 858 de 2025 (redes) suspendido por el Consejo de Estado, Res. 373 de 2026 (tiempos de urgencias), Res. 1843 de 2025 (examenes ocupacionales), Res. 2335 de 2023 (referencia), Res. 948 de 2026 (RIPS).
- Pendiente: wompi.php (subida manual) para abrir tecnico y profesional; subida de +$10.000 del 21 de noviembre.

## 2026-11-19 · ESE por nivel en el servidor (cierra el hueco de niveles) - paso 1: php.pak
- Que: index.php y lib.php ahora saben servir los datos de ESE por nivel. Los datos viajaran en tres bloques (d-ese-asi, d-ese-tec, d-ese-pro) y cada cliente recibe solo los niveles de su plan (ce_ese_lv). El modulo ?js=dese devuelve el arranque (d-ese) mas esos bloques. ce_niv_opciones('ese') ahora suma niveles cuando el codigo trae varios (ese-asi+ese-pro).
- Compatible hacia atras: si la cartilla aun trae el d-ese viejo (sin bloques por nivel) el servidor se comporta como antes.
- Paso 2 (mas tarde, despues de que el servidor instale este php.pak): se sube la cartilla con los bloques por nivel. IMPORTANTE para la otra IA: al regenerar cartilla.enc conserva los bloques <script id="d-ese-asi|tec|pro"> y el d-ese de arranque; no vuelvas a poner un solo d-ese con todos los datos. El armado esta en /tmp/cce/ese2/build.py (si no existe, pide a Ariel que lo regenere).

## 2026-11-19 · ESE por nivel - paso 2: cartilla con bloques por nivel
- Que: la cartilla ahora trae los datos de ESE en d-ese-asi, d-ese-tec y d-ese-pro (mas el d-ese de arranque) y el servidor entrega a cada cliente solo los niveles de su plan. Tambien: tec/pro con capitulo n-estado y mapas por empleo actualizados.
- IMPORTANTE para la otra IA: al regenerar cartilla.enc conserva esos bloques; no pongas de nuevo un solo d-ese con todos los datos.

## 2026-11-19 · CAR por nivel - paso 1 (php.pak)
- Que: el servidor ya sabe entregar los datos de CAR por nivel (d-car-asi/tec/pro). Nueva funcion ce_car_lv en lib.php; ce_niv_opciones de CAR ahora suma niveles cuando el plan trae varios (antes solo devolvia el primero). index.php sirve ?js=dcar con el bloque base mas los niveles del plan y arma la pagina igual que con ESE. Ademas el hash de cache de ESE y CAR ahora incluye el bloque base.
- Compatible con la cartilla actual (si no existe d-car-asi usa el camino de siempre). La cartilla con los bloques por nivel va en el paso 2.
- Para la otra IA: no regeneres br-dcar (la copia brotli de los datos de CAR); con bloques por nivel se quita.

## 2026-11-19 · CAR por nivel - paso 2: cartilla con bloques por nivel
- Que: los datos de CAR ahora viajan en d-car-asi, d-car-tec y d-car-pro (mas el d-car base con ofertas y competencias). Cada bloque trae los capitulos, las preguntas por nivel (con _o = posicion original), las fichas por empleo y los textos que esas fichas usan. El servidor entrega a cada cliente solo los niveles de su plan.
- IMPORTANTE para la otra IA: al regenerar cartilla.enc conserva esos bloques (y los de ESE); no vuelvas a un solo d-car con todo ni regeneres br-dcar. Constructor en /tmp/cce/car2/build.py de la sesion de Ariel.

## 2026-11-19 · Docentes por nivel - paso 1 (php.pak)
- Que: el servidor ya sabe entregar los datos de Docentes por nivel (d-doc-pri/sec/ori/dir). lib.php: ce_doc_lv, ce_lv_keys, ce_lv_own. index.php: ?js=ddoc y el armado de la pagina usan esas funciones para ESE, CAR y Docentes. Compatible con la cartilla actual (si no hay bloques por nivel usa el camino de siempre).
- Para la otra IA: al regenerar la cartilla no vuelvas a un solo d-doc con todo ni regeneres br-ddoc.

## 2026-11-19 · Docentes por nivel - paso 2: cartilla con bloques por nivel
- Que: los datos de Docentes ahora viajan en d-doc (capitulos comunes) mas d-doc-pri, d-doc-sec, d-doc-ori y d-doc-dir (capitulos propios de cada nivel y preguntas/lecciones de ese nivel, con _o = posicion original). El servidor entrega a cada cliente solo los niveles de su plan.
- IMPORTANTE para la otra IA: al regenerar cartilla.enc conserva esos bloques (y los de ESE y CAR); no vuelvas a un solo d-doc con todo ni regeneres br-ddoc. Constructor en /tmp/cce/car2/build_doc.py de la sesion de Ariel.

## 2026-11-19 · Arreglo: ESE por nivel devolvia 403 (php.pak)
- Que: la comprobacion de seguridad de ?js=dese buscaba un texto que el bloque de ESE no trae y respondia 403, por eso la cartilla de ESE salia vacia. Ahora busca D.ofertas=D.ofertas.concat. CAR y Docentes no estaban afectados.

## 2026-11-19 · Compras de un mismo cliente se suman a su codigo (wompi.php, subido a mano a acceso/)
- Que: cuando un pago aprobado trae un correo que ya tiene un codigo de pago vigente (accesos_admin con ese correo, no gratis, sin fecha fin vencida), el plan nuevo se suma a ese codigo (accesos.c y accesos_admin.c quedan como "car-pro,ese-asi"), se suma el monto en "p" y el pedido muestra el codigo de siempre (marca unido=true). No se crea codigo nuevo.
- Reglas: DIAN y Procuraduria solo se suman si el codigo aun no tiene ese concurso (cada pago fija un solo nivel); CAR, Docentes y ESE se suman si el codigo aun no tiene ese plan/nivel (y se libera niveles[concurso] para que elija entre los que tiene). Si no aplica, se crea codigo nuevo como antes. Cuenta gratis nunca recibe plan.
- El correo, el aviso por WhatsApp y el aviso de venta cambian de texto cuando unido=true. wompi.php NO esta en el repo: es el archivo que Ariel sube a mano a acceso/ (copia en /tmp/cce/out/wompi.php de la sesion de Ariel).
- Para la otra IA: si creas codigos o cambias planes desde el administrador o el bot, respeta que un codigo puede traer varios planes separados por coma (ce_niv_opciones, ce_niv_concursos, ce_car_lv, ce_ese_lv, ce_doc_lv ya lo leen asi).

## 2026-11-19 · Paginas de cargos de ESE 2 para buscadores (sitio.pak)
- Que: 266 paginas nuevas en /cargos/ese-2/<cargo>-<codigo>-<grado> (una por denominacion, codigo y grado) mas el indice /cargos/ese-2/, con la misma plantilla de las de Procuraduria. Cada una trae el nivel y el precio, los ejes tematicos priorizados para ese cargo con los titulos de sus lecciones, la lista de OPEC con su ESE y vacantes, boton de pago con el nivel (/pagar.html?c=ese&nivel=...) y cargos parecidos. 267 entradas nuevas en sitemap.xml. La pagina /concursos/ese-2 ahora enlaza al indice.
- Servidor: actualizar.php (se sube a mano) ahora acepta cargos/(dian|procuraduria|ese-2)/. Ariel ya lo subio. Si se vuelve a regenerar actualizar.php desde otra copia, conservar ese-2 en la lista.
- Alza del 21 de noviembre: estas paginas llevan el precio escrito. Para actualizarlas: cd /tmp/cce/page && ALZA=10000 FECHA=<dia> python3 mkcargos_ese.py (genera de nuevo las 266 paginas y el sitemap) y volver a empaquetar sitio.pak. Los precios son 40/45/50 mil mas ALZA.
- Para la otra IA: no borres cargos/ese-2 al regenerar sitio.pak; el generador es mkcargos_ese.py en la sesion de Ariel.

## 2026-11-19 · Buscadores: los resultados de ESE llevan a la pagina de cada cargo
- Que: en el buscador del inicio (y en el menu movil, que lo usa) los resultados de ESE 2 ahora llevan a /cargos/ese-2/<cargo>-<codigo>-<grado> con el boton "Ver mi cargo" (antes iban a /concursos/ese-2#opec= con "Ver ofertas"). El buscador de /concursos/ese-2 tambien muestra "Ver mi cargo" como primer boton de cada oferta. La direccion se arma en el navegador con la funcion ESEG a partir de la denominacion, el codigo y el grado.
- Para la otra IA: si regeneras index.html o ese-2.html conserva ESEG y los botones "Ver mi cargo". Los demas concursos no cambian (CAR sigue con "Ver ofertas").

## 2026-11-19 · Paginas de cargos de CAR y Docentes para buscadores (sitio.pak)
- Que: 97 paginas en /cargos/car/<cargo>-<codigo>-grado-<n> y 23 en /cargos/docentes/<cargo> (mas un indice en cada carpeta y el sitemap), con la plantilla de las de ESE. Cada una trae ejes tematicos y titulos de lecciones segun el nivel (CAR pondera por el perfil del codigo, Docentes usa el area del cargo), ofertas OPEC, precio y boton de pago.
- Buscadores: el inicio, corporaciones-autonomas-regionales.html y docentes.html ahora llevan cada resultado a su pagina de cargo (boton "Ver mi cargo"); las dos paginas de concurso enlazan al indice.
- Servidor: actualizar.php (se sube a mano) acepta cargos/(dian|procuraduria|ese-2|car|docentes)/. Si se regenera desde otra copia, conservar esa lista.
- Alza del 21 de noviembre: llevan el precio escrito. Regenerar con: cd /tmp/cce/page && ALZA=10000 FECHA=<dia> python3 mkcargos_cd.py (y mkcargos_ese.py), luego packsite.py.
- Para la otra IA: no borres cargos/car ni cargos/docentes al regenerar sitio.pak.

## 2026-11-19 · DIAN: se retiran las paginas de cargos (sitio.pak)
- Que: el concurso DIAN ya paso la prueba, asi que las 310 paginas de /cargos/dian/ (y su indice) quedan como paginas minimas que redirigen a /dian (meta refresh + canonical a /dian + noindex). Se quitaron del sitemap. En index.html y dian.html los resultados de DIAN ya no enlazan a esas paginas (u vacio: quedan Pagar y WhatsApp) y se quito el enlace al indice en dian.html.
- Se conserva: la pagina principal /dian, la cartilla de adentro y los pagos. No hay que tocar el servidor ni .htaccess: actualizar.php sobrescribe esos archivos con los stubs.
- Para la otra IA: no regeneres cargos/dian con contenido; si hace falta, dejalos como stubs a /dian.

## 2026-11-20 · SEO: titulos y descripciones mas cortos en paginas por cargo (sitio.pak)
- Que: auditoria tecnica del sitio (997 paginas). Habia titulos de mas de 65 caracteres y descripciones de mas de 165 en las paginas de CAR, Docentes y ESE (Google los corta). Se acortaron en los generadores (mkcargos_cd.py y mkcargos_ese.py, funcion fit) y se regeneraron las 386 paginas. No hay titulos ni descripciones repetidos entre paginas por cargo; el sitemap (982 direcciones) no tiene duplicados ni archivos faltantes.
- No se toco: las guias y pagar.html no llevan description ni canonical porque son noindex a proposito.
- Pendiente (no urgente): titulos largos en unas 95 paginas "otras" (guias, noticias).

## 2026-11-20 · SEO: bloque de cargos mas buscados en las portadas de ESE, CAR y Docentes (sitio.pak)
- Que: en concursos/ese-2.html, concursos/corporaciones-autonomas-regionales.html y concursos/docentes.html se reemplazo el enlace unico al indice por un bloque "cargos con mas ofertas" (14 en ESE y CAR, 22 en Docentes) con enlace directo a la pagina de cada cargo y al indice. Se ordena por numero de OPEC. Sirve para que Google descubra y valore esas paginas.
- Datos que lo motivaron (Search Console, 28 dias hasta 18-nov): 1.250 clics; las paginas por cargo de Procuraduria dan 129 clics (207 de 380 con impresiones, posicion media 6,1); las de DIAN daban 493 clics (casi 40 %) y quedaron como redireccion con noindex por decision de Ariel el 19-nov. ESE, CAR y Docentes aun sin datos (paginas nuevas).
- Si se regeneran las paginas por cargo, repetir este bloque (se arma leyendo cargos/<concurso>/index.html).

## 2026-11-20 · SEO Procuraduria: descripciones con "ejes tematicos" (sitio.pak)
- Que: en las 380 paginas de /cargos/procuraduria/ la meta description ahora empieza con "Ejes tematicos y N lecciones para <cargo>, Procuraduria 2026 (Conv. X)". Motivo: Search Console muestra que la gente busca "ejes tematicos concurso procuraduria 2026", el codigo del cargo ("3pu-15", "4sp-12") y "citador procuraduria". Titulos sin cambio (ya eran unicos).
- Para la otra IA: si se regeneran estas paginas, conservar esa redaccion.

## 2026-11-20 · SEO Procuraduría: páginas hub por cargo-código
- Nuevo generador /tmp/cce/page/mkhub_pgn.py: 48 páginas hub en cargos/procuraduria (una por cargo+código con varias dependencias, p. ej. profesional-universitario-3pu-15) con título "{cargo} Procuraduría 2026: ejes temáticos", lista de dependencias y CTA de pago.
- Cada página de dependencia enlaza a su hub desde "Sigue estudiando". Hubs añadidos al sitemap (sitemap deduplicado).
- Objetivo: reducir páginas casi iguales y concentrar la búsqueda por cargo.

## 2026-11-20 · Decisión: NO subir precios por ahora
- Ariel decidió no cambiar precios (ventas bajas). No se regeneraron páginas con ALZA.
- Pendiente de decidir: wompi.php aplica +10000 automático desde epoch 1795237200 (21 nov 00:00 Bogotá). Confirmar con Ariel si se quita esa fecha.

## 2026-11-30 · Docentes: Guía 34 de 2026, enfoques y nombres de áreas (cartilla.enc)
- Que: (1) lección nueva en fd-gd (bloque d-doc-dir, _o 16): "Los enfoques de la Guía 34 de 2026: formación integral, liderazgo distribuido y los demás", con los 10 enfoques de la p. 10 de la Guía, liderazgo distribuido (pp. 13, 16, 23-24), caso y "cómo te lo preguntan". (2) 5 preguntas de caso nuevas en fd-gd (_o 107 a 111, nuevo=true, respuestas 1/0/2/3/1). (3) Donde el texto habla de la Guía 34 o de la autoevaluación se cambiaron los nombres viejos de las áreas por los de 2026 (directiva y estratégica, académica y pedagógica, administrativa y financiera, y de la comunidad): fun-aula (pri y sec), fd-gd (lección 0 y una pregunta), esp-frec, esp-fcoo y esp-rec. No se tocaron los títulos "Gestión directiva/académica/administrativa/comunitaria" de las competencias funcionales ni la evaluación de desempeño, porque esos nombres son los del Manual (Res. 3842 de 2022) y del Decreto 3782.
- Fuentes: MEN, Guía 34 actualizada (PDF articles-430002_recurso_3, pp. 10, 66-67) y comunicado del 6 de agosto de 2026 (19 a 15 procesos, 93 a 45 componentes).
- Revisado: la "Circular 134 del 22 de septiembre de 2026" que circula en redes es de la SED Nariño, no del MEN; no se usó.
- Para la otra IA: se respetaron los bloques por nivel (solo cambió el contenido de d-doc-pri, d-doc-sec y d-doc-dir); no se regeneró br-ddoc.

## 2026-11-30 · Admin: registro de envíos de correos (php.pak + cartilla.enc)
- Problema: si un envío masivo se cortaba (límite diario, sin conexión, se cerró la página), no se sabía a quién le llegó y a quién faltaba.
- Servidor (acceso/lib.php y api.php): ops nuevas msg_camp_crear, msg_camp_lista y msg_camp_ver. Cada envío masivo crea un registro en ce_data/campanas/<id>.json (se guardan los 80 más recientes) con el asunto, el cuerpo, la imagen, el botón y la lista de destinatarios. msg_enviar acepta "camp" y marca a cada persona: ok, fallo (con el error) u omitido (baja, sin correo, sin mercadeo, sin código, correo no válido). El límite diario NO se marca: esa persona queda pendiente. Los programados también crean su registro (campo camp en programados.json) y lo pasan en cada tanda.
- Panel (Email marketing): botón «📋 Registro de envíos» con la lista de envíos (enviados, pendientes, fallos, omitidos) y el detalle persona por persona, filtros, «⬇ Descargar CSV», «Copiar correos pendientes» y «▶ Continuar con los pendientes», que reenvía el mismo correo solo a pendientes y fallidos. Registran: Enviar ahora, Lista CSV, Avance de clientes y Programados.
- Compatible: si el servidor aún no tiene el lib.php nuevo, el panel envía como antes (sin registro).
- Para la otra IA: al regenerar la cartilla conserva campIni, campDlg y el parámetro camp en los tres envíos; al regenerar lib.php conserva $cm(...) en msg_enviar.

## 2026-11-30 · Nueva página SEO: Curso concurso Procuraduría 2026 (sitio.pak)
- Página nueva /guias/curso-concurso-procuraduria-2026 (palabra clave "curso concurso Procuraduría"). Presenta la cartilla como curso virtual a tu ritmo (sin clases en vivo): cómo funciona, qué incluye, módulos (ejes), pesos de la prueba, plan de estudio sugerido de diciembre a mayo, precios por nivel ($50.000 a $65.000), CTA a pagar.html?c=pgn, buscador de ejes y WhatsApp. JSON-LD: BreadcrumbList, Course (AggregateOffer 50000-65000 COP) y FAQPage (7 preguntas).
- Generador: /tmp/cce/page/mkcurso_pgn.py (usa como plantilla guias/material-de-estudio-procuraduria-2026.html).
- Enlaces internos agregados en «Sigue estudiando» de: material de estudio, guía Procuraduría 2026, ejes temáticos (concursos y guias). Sitemap: nueva URL.
- OJO otra IA: este paquete se armó desde el sitio.pak vigente (no desde /tmp/cce/site2, que está desactualizado).

## 2026-12-01 · Noticia: Procuraduría publicó la lista definitiva (consolidado de admitidos y no admitidos) (sitio.pak)
- QUÉ SE HIZO: noticia nueva guias/noticia-procuraduria-lista-definitiva-admitidos-publicada (NewsArticle, tarjeta propia og-noticia-procuraduria-lista-definitiva-admitidos-publicada.png, bloque Compartir y resumen ce-copy con emojis). Es la noticia principal de /guias/noticias-concursos (la de DIAN acceso a pruebas pasó a la primera tarjeta de "Últimas noticias"), está de primera en "Para no perderte" y en el sitemap. La noticia del 8 de nov (calendario hasta la lista definitiva) lleva aviso de actualización con enlace a la nueva.
- DATOS (de la captura del portal oficial que mandó Ariel): aviso "Consolidado de la Lista de Admitidos y No Admitidos etapa de Verificación de Requisitos Mínimos" publicado el 2026/11/30 8:00 p. m.; "Decisión recursos de apelación" el 2026/11/26 8:00 a. m.; contador del portal: 295.925 inscritos y 38.940 preinscritos. La fecha de la prueba sigue sin publicarse (mayo de 2027 como preliminar).
- CÓMO: herramientas/noticias/mknot_pgn_lista.py (clona la noticia del 8 de nov como plantilla) y og-procuraduria-lista-definitiva.html (tarjeta, fuentes locales Inter/DejaVu porque /tmp/cce/fonts ya no existe). Paquete armado desde el sitio.pak vigente.
- FALTA (Ariel): pedir indexación en Search Console y pasar el enlace por el depurador de Facebook.

## 2026-12-01 · Email marketing: aparecen todos los contactos (registrados gratis, clientes de todos los concursos) (php.pak + cartilla.enc)
- Problema (Ariel): en Email marketing no aparecían los registrados con cuenta gratis (simulacros/cursos gratis), ni los clientes de ESE, CAR y Docentes al filtrar, y el panel abría solo con "Clientes".
- Servidor (cm_contactos en acceso/lib.php): las cuentas gratis de accesos_admin (c='gratis') ahora salen con tipo 'reg', origen "cuenta gratis", concurso = sus intereses (sub + interes, p. ej. "pgn doc") y fecha de alta; antes salían como "cliente" con concurso "gratis" y el filtro por concurso las escondía. Siguen usando el id c:<fp>, así que msg_enviar y el registro de envíos funcionan igual.
- Panel: «Quiénes» abre en "Todos" (antes "Clientes con código"); opción nueva "Registrados con cuenta gratis"; "Clientes con código" pasa a "Clientes que compraron". «Concurso» agrega ESE y Docentes; CAR ahora también reconoce "Corporaciones Autónomas Regionales" (texto de los suscriptores) y ESE reconoce "E.S.E. 2". La columna de origen dice "cuenta gratis".
- Recordatorio: un mensaje marcado como comercial solo sale a quienes autorizaron mercadeo (suscriptores con casilla, clientes y registrados con mk).

## 2026-12-03 · Email marketing: filtro «Interesados que aún no compran» (cartilla.enc)
- Qué: opción nueva en «Quiénes». Muestra suscriptores y registrados con cuenta gratis que no han comprado el acceso al concurso elegido en «Concurso» (cruce por correo, sin mayúsculas, y por los últimos 10 dígitos del celular contra los contactos tipo cli). Quien compró otro concurso sí aparece; con Concurso = Todos se excluye a cualquiera que haya comprado algo. Índice de clientes calculado una vez por carga del panel (ixc/yaCompro, CCF con las mismas expresiones del filtro de concurso).
- Por qué: Ariel quiere hacer seguimiento (secuencia de correos) a los interesados que no han comprado, sin escribirle de venta a quien ya pagó.
- Solo cambia el panel; el servidor no se tocó. Maqueta aprobada por Ariel el 3 de dic.

## 2026-12-07 · Panel: permiso de mercadeo visible y «Datos de una persona» sin ventanas emergentes
- Qué: cada cliente muestra «📣 mercadeo» o «sin mercadeo» junto al nombre; pestañas y filtro nuevos «🎯 Prospectos» (cuenta gratis, con mercadeo, sin compra) y «📣 Mercadeo»; «Datos de una persona» usa un cuadro dentro de la página en vez de prompt().
- Por qué: saber de un vistazo a quién se le pueden enviar ofertas por WhatsApp y evitar ventanas que bloquean el navegador.

## 2026-12-07 · Correos de códigos sin límite diario
- Qué: los correos no comerciales que llevan {codigo} (entrega de códigos) o que van a 5 personas o menos ya no se detienen por el límite diario de envíos; siguen contando en el total del día. Las campañas y los correos comerciales mantienen el límite.
- Por qué: que la entrega de códigos a clientes nunca se frene aunque ese día ya se haya llegado al tope de correos masivos.

## 2026-12-07 · Imagen del correo informativo de Procuraduría
- Qué: se agrega og-correo-pgn-ultima-hora.png (1200x630) en la raíz del sitio.
- Por qué: es la imagen del correo «No lo dejes para última hora», programado desde el panel.

## 2026-12-18 22:00 (Bogotá) — Herramienta de cifrado guardada en el repo (herramientas/cifrado/ce.py)
- QUÉ: se agrega herramientas/cifrado/ce.py con dec_cartilla, enc_cartilla, verify_pak, sign_pak y rw (editar php.pak / sitio.pak). La clave NO está en el repo: se lee de la variable de entorno CE_UPD_KEY.
- POR QUÉ: el espacio de trabajo de la IA se reinició y se perdieron la herramienta y la clave, que solo vivían en /tmp. Sin ellas no se podía editar la cartilla.
- CÓMO: el formato se tomó del actualizador del servidor (concursosdelestado.com/acceso/actualizar.php, cron de cPanel). cartilla.enc = "CE1" + iv(16) + HMAC-SHA256(32) + AES-256-CBC(gzip(html)); llaves sha256("enc"+clave) y sha256("mac"+clave). Paquetes: "CP1"/"CS1" + HMAC-SHA256(sha256("php"/"site"+clave), zip) + zip. Verificado: descifra el cartilla.enc publicado y queda idéntico a ce_data/cartilla.html del servidor (87.681.371 bytes), ida y vuelta correcta, firmas de php.pak y sitio.pak válidas.
- QUÉ FALTA: nada en la cartilla. Ariel guarda la clave; si alguna vez se filtra, cambiarla en la configuración del servidor (upd_key) y volver a cifrar/firmar los tres archivos con la nueva.

## 2026-12-18 22:30 (Bogotá) · Procuraduría: lección «Principios rectores y generalidades del proceso (Ley 1952, Ley 2094 y Sentencia C-030 de 2023)» (cartilla.enc)
- QUÉ: en s-pgn, capítulo DISC, lección nueva (marcada Nuevo) con términos clave, cinco ideas para la prueba y la parte resolutiva de la C-030 de 2023 en cursiva, más 3 casos situacionales de 3 opciones (correctas en B, C y A; ninguna es la más larga). CE_NUEVOS: "DISC":"2026-12-18" (etiqueta en el capítulo por 3 días). br-pgn regenerada, CE-PUB 50147913.
- POR QUÉ: lección aprobada por Claudia el 18-dic-2026 para todos los cargos con eje disciplinario.
- CÓMO: PARCHE al final de s-pgn (módulo «pgn_disc_c030_2023.js»), sin tocar nada de lo existente. La lección se agrega AL FINAL de DISC (índice 39) para no correr los índices de las demás (avance guardado de los clientes, enlaces DISC/n, plan semanal). El parche: (1) envuelve PSC para que la vea todo cargo que tenga «Código General Disciplinario: principios» (DISC/5) o «El procedimiento unificado de la Ley 1952…» (DISC/34); (2) envuelve course para meterla en el plan justo después de principios o, si no la tiene, antes del procedimiento; (3) envuelve NXT, PRV, LPOS y chapter para que en la lista y en «Siguiente/Anterior» aparezca justo después de principios (o antes del procedimiento). Script con el texto de la lección fuera del repo (contenido pago), en el espacio de trabajo de la IA (scratchpad/c030/build.py). Verificado: fuera del parche, br-pgn, CE_NUEVOS y CE-PUB, el archivo es idéntico al anterior; ida y vuelta del cifrado correcta; Chromium 400 px con Asesor 1AS-19 (DISC completo: queda 7.ª de 40, después de principios), Técnico Administrativo 4TM-16 (alcance parcial: aparece antes del procedimiento y entra en su plan) y Conductor 6CH-08; sin errores de JS ni desbordes.
- QUÉ FALTA: nada. Si se agrega otra lección a DISC con push, el parche sigue funcionando porque busca las lecciones por título.

## 2026-12-18 23:30 (Bogotá) · Procuraduría: casos descuadrados y citas desactualizadas (cartilla.enc)
- QUÉ:
  1. Casos descuadrados: desde el 13-dic, 319 preguntas de 111 casos del simulacro/quiz mostraban el caso, la pregunta, las opciones o la explicación de otro caso. Quedan otra vez idénticas a como estaban antes del 13-dic (915 de 915 comprobadas). Las 8 preguntas de minero-energético siguen con sus 4 opciones.
  2. Citas: Ley 1474 de 2011 arts. 1 y 2 con el texto vigente (Gestor Normativo de Función Pública; modificados por los arts. 31 y 33 de la Ley 1778 de 2016), en el texto literal, la explicación, el glosario y el mapa de las lecciones de anticorrupción (de ahí salen 2 preguntas del quiz, que se corrigen solas). Antes decían «pena privativa de la libertad… salvo delitos culposos», «2,5 %» y solo Presidencia, gobernaciones y alcaldías; el vigente dice delitos o faltas de la Ley 1474, convenciones anticorrupción, personas jurídicas, inhabilidad preventiva, «2 %» e incluye Congreso. Los 20 años siguen. Acuerdo 060 de 2001 → Acuerdo 001 de 2024 (que lo derogó) en «Redacción de comunicaciones oficiales». Decreto 943 de 2014: se aclara que el MECI hoy va integrado al MIPG (Decreto 1499 de 2017). Acuerdo 001 de 2024 art. 4.3.2.2 completo (faltaba el elemento 4, metadatos), del PDF oficial del AGN.
- POR QUÉ: auditoría de Procuraduría del 18-dic (informe en el Drive, carpeta CONCURSO PROCURADURIA).
- CÓMO: CAUSA del descuadre: el módulo «pgn_ux_zzzzzzzzzzzz_casos.js» reemplaza preguntas por POSICIÓN en PCASOS; la lección minero (c0631ee, 13-dic) metió 2 casos en las posiciones 12 y 13 de la lista base y corrió todo lo demás. Se sacaron de la lista y se agregan al final de s-pgn (módulo «pgn_terr_minero_casos_final.js»). Citas: módulo final «pgn_citas_vigentes_2026_12_18.js» con 13 reemplazos exactos en el HTML de las lecciones (busca la lección por título; no mueve índices; window.__pgnCitas informa cuántos aplicó: 13 de 13). Scripts fuera del repo (scratchpad/minero/fix.py y build2.py). br-pgn regenerada, CE-PUB 50161300. Verificado: fuera de s-pgn, br-pgn y CE-PUB el archivo es idéntico; ida y vuelta del cifrado correcta; Chromium 400 px con 3 perfiles: todas las lecciones abren, sin errores, sin enlaces rotos ni desbordes; la lección C-030 sigue en su lugar.
- REGLA PARA LA OTRA IA: en Procuraduría NUNCA insertar casos en medio de PCASOS ni lecciones en medio de un capítulo: hay parches que trabajan por posición. Siempre agregar al final con un módulo nuevo.
- QUÉ FALTA (de la auditoría): lecciones mal asignadas en el plan de algunos cargos, la correcta como la más larga (289 evidentes), 405 explicaciones cortas, 7 huecos de cobertura, duplicados, y verificar unas 330 citas de normas sin PDF.
