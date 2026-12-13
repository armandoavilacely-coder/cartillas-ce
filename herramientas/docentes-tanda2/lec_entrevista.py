Q1="La inasistencia del aspirante a la entrevista en la fecha, hora y lugar señalados en la citación se entenderá como no presentación de la prueba y se calificará en cero (0) puntos."
Q2="El plazo para realizar las reclamaciones por esta prueba es de cinco (5) días hábiles contados a partir del día siguiente a la publicación de los resultados"
Q3="A partir del día siguiente al acceso a los documentos objeto de reserva, el aspirante contará con un término de dos (2) días hábiles para completar su reclamación"
Q4="Contra la decisión que resuelve la reclamación de Resultado de la Prueba de Entrevista no procede ningún recurso."
Q5="será publicada la citación a entrevista a los aspirantes que hayan aprobado la prueba eliminatoria de Aptitudes y Competencias Básicas y superado la verificación del cumplimiento de requisitos para el empleo"
def bq(t,q): return '<blockquote class="norma"><b>'+t+'</b><i>“'+q+'”</i></blockquote>'
A="Anexo técnico Docentes y Directivos Docentes 2026, "
L={"t":"Psicotécnica y entrevista · El trámite de la entrevista: citación, inasistencia y reclamaciones","nuevo":True,"p":[
"<p><b>Imagina.</b> Pasaste la prueba escrita y quedaste admitido. Una semana después te llega la citación a entrevista para un sábado a las 8:00 a. m., en otra ciudad. Ese día tienes el matrimonio de tu hermana. ¿Puedes pedir otra fecha? ¿Qué pasa si no vas? Si te va mal, ¿cómo reclamas?</p>",
"<p><b>Quién es citado.</b> Solo quienes aprobaron la prueba eliminatoria de aptitudes y competencias básicas y superaron la verificación de requisitos. La CNSC avisa la fecha de la citación con al menos <b>cinco días hábiles</b> de anticipación en SIMO; allí consultas lugar, fecha y hora con tu usuario.</p>",
bq(A+"num. 6.4 (citación)",Q5),
"<p><b>Si no asistes, sacas cero.</b> La fecha y la hora no se reprograman por situaciones particulares, caso fortuito ni fuerza mayor, porque la prueba se aplica a todos en una misma programación. Esa regla la aceptas al inscribirte. La excepción son los <b>ajustes razonables</b> y las medidas de accesibilidad para personas con discapacidad, o lo que ordene una autoridad competente.</p>",
bq(A+"num. 6.4 (inasistencia)",Q1),
"<p><b>Cómo se califica.</b> De 0 a 100 puntos, con dos decimales truncados, y pesa el 10 % del puntaje total. Evalúa las competencias comportamentales del empleo según la Resolución 3842 de 2022, con la rúbrica y el panel que fije el protocolo.</p>",
"<p><b>Si no estás de acuerdo con el resultado.</b> Reclamas solo por SIMO, dentro de los cinco días hábiles siguientes a la publicación. Si en la reclamación pides ver la prueba, te citan en la misma ciudad de aplicación y no puedes copiarla, fotografiarla ni escanearla. Desde el día siguiente a ese acceso tienes dos días hábiles para completar tu reclamación.</p>",
bq(A+"num. 6.6 (plazo para reclamar)",Q2),
bq(A+"num. 6.6 (acceso a la prueba)",Q3),
"<p><b>La respuesta es definitiva.</b> La CNSC o la universidad contratada puede responder de forma conjunta a todas las reclamaciones. Contra esa decisión no hay recurso.</p>",
bq(A+"num. 6.6 (recursos)",Q4),
"<p><b>Para el examen y para la vida real.</b> Revisa SIMO con frecuencia y prevé desde ya cómo llegar a la ciudad de aplicación. Si tienes una discapacidad, pide el ajuste razonable a tiempo. Ten presentes tres plazos: <b>5 días hábiles</b> de aviso de la citación, <b>5 días hábiles</b> para reclamar y <b>2 días hábiles</b> para completar la reclamación después de ver la prueba.</p>"
]}
QS=[
 {"q":"Andrea recibió la citación a entrevista para el sábado en Tunja. Ese día tiene una cirugía programada de su hijo y escribe a la CNSC para pedir que la cambien al lunes. Según el anexo técnico, ¿qué pasa si no se presenta el sábado?",
  "o":["Se califica con cero, porque la fecha no se reprograma por situaciones particulares","Se le reprograma si presenta la constancia médica dentro de los tres días siguientes","Queda excluida del concurso, porque la entrevista es una prueba eliminatoria","Conserva el puntaje de las otras pruebas y la entrevista no cuenta en su total"],"a":0,
  "e":"Anexo técnico, num. 6.4: la inasistencia se califica con cero y las fechas no se reprograman por situaciones particulares, casos fortuitos o de fuerza mayor. La entrevista es clasificatoria, no eliminatoria: sacar cero no te saca del concurso, pero te quita hasta 10 puntos del total."},
 {"q":"Julián vio su resultado de entrevista el martes y quiere reclamar. Un compañero le dice que puede hacerlo por correo a la universidad durante todo el mes. ¿Qué indica el anexo técnico?",
  "o":["Que puede reclamar por correo o por SIMO dentro de los diez días hábiles siguientes","Que puede reclamar solo por SIMO, dentro de los cinco días hábiles siguientes a la publicación","Que debe presentar primero un derecho de petición ante la CNSC y luego la reclamación","Que solo puede reclamar si su puntaje quedó por debajo de 60 puntos en la entrevista"],"a":1,
  "e":"Anexo técnico, num. 6.6: el plazo es de cinco días hábiles contados a partir del día siguiente a la publicación, y las reclamaciones solo se reciben por SIMO."},
 {"q":"En su reclamación, Marcela pidió ver su prueba de entrevista. La citaron, revisó el material el jueves y quiere completar los argumentos. ¿Con qué plazo cuenta y qué no puede hacer durante el acceso?",
  "o":["Cinco días hábiles; puede tomar fotos de la rúbrica para sustentar el reclamo","Diez días hábiles; puede pedir una copia escaneada de la calificación del panel","Dos días hábiles desde el día siguiente al acceso; no puede reproducir la prueba","Un día hábil; puede llevar a un abogado que grabe la sesión de revisión"],"a":2,
  "e":"Anexo técnico, num. 6.6: desde el día siguiente al acceso tiene dos días hábiles para completar la reclamación, y en ningún caso está autorizada la reproducción física o digital (fotocopia, fotografía, escaneo)."},
 {"q":"La universidad respondió la reclamación de entrevista de Pedro con una respuesta igual para todos los reclamantes y le mantuvo el puntaje. Pedro quiere interponer un recurso de reposición. ¿Qué indica el anexo técnico?",
  "o":["Que procede la reposición ante la CNSC dentro de los diez días siguientes","Que procede la apelación ante la secretaría de educación de su entidad","Que la respuesta conjunta es inválida y debe repetirse la entrevista","Que contra la decisión que resuelve la reclamación no procede ningún recurso"],"a":3,
  "e":"Anexo técnico, num. 6.6: se permite la respuesta conjunta, única y masiva, y contra la decisión que resuelve la reclamación de entrevista no procede ningún recurso."},
]
