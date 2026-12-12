# Cartilla Docentes 2026: diagnóstico y mejoras del 11 de diciembre de 2026

Concursos del Estado · Ariel Ávila

## 1. Diagnóstico (11 dic, 11:30)

### Qué evalúa la CNSC (Anexo técnico, numeral 2.1)

Prueba de aptitudes: 55 %, eliminatoria (mínimo 60 docentes, 70 directivos). Cuatro componentes:

1. Lectura crítica.
2. Razonamiento cuantitativo.
3. Competencias blandas (liderazgo, ética, trabajo en equipo, ciudadanía).
4. Conocimientos disciplinares del empleo y competencias pedagógicas.

Los tres primeros son iguales para todos; el cuarto cambia por empleo.

### Cómo estaba la cartilla

- 521 lecciones y 1.428 preguntas de docentes.
- Tronco común: 110 lecciones y 312 preguntas. Lectura crítica y razonamiento: solo 12 lecciones y 65 preguntas.
- Primaria y preescolar (los empleos con más vacantes): 32 preguntas disciplinares en total.
- Orientador: paga $60.000 y recibía 431 preguntas, menos que primaria (520) y secundaria (851).
- Química y física (empleos aparte en la OPEC): unas 5 y 6 preguntas propias.
- Sociales 11, inglés 27, artes plásticas 1, escénicas 3, educación física, religión, filosofía y tecnología 15 cada una, economía 9.

### Problemas de calidad

- La opción correcta era la más larga en el 46 % de las preguntas.
- La letra D casi no era respuesta correcta (274 frente a 367 a 396 de A, B y C).
- 286 preguntas con 3 opciones.
- Fuentes genéricas: todas las áreas muestran la misma lista (un docente de religión ve los lineamientos de matemáticas).

### Fortalezas

- Preguntas situacionales y todas con explicación.
- Directivos y competencias funcionales bien construidos.
- Páginas del sitio al día (31.211 vacantes, 23 empleos, inscripción con reserva del 23 nov 2026 al 15 ene 2027, Res. 11673).
- La «Guía de estudio» de Drive (26 nov) es coherente con el anexo.

### Desactualizaciones en el material de Drive

En «Concurso docente 2026, tu ruta paso a paso (v5)»:

- Dice «cinco componentes»; el anexo dice cuatro.
- Cita el numeral 2.2; los componentes están en el 2.1.
- Fecha de inscripción con reserva vieja; la vigente es 23 nov 2026 a 15 ene 2027 (Res. 11673).
- «Información revisada el 6 de noviembre».
- Menciona cartillas para DIAN, que ya no se vende.

En los documentos del proyecto: 27.000 vacantes y precios viejos (35 a 50 mil). Hoy: 31.211 vacantes y 50 a 65 mil.

## 2. Lo que se hizo y se publicó

### Publicación 1 (commit 559413e)

- Lectura crítica y razonamiento cuantitativo (tronco común): 65 → 175 preguntas, 2 lecciones nuevas (falacias y sesgos; tasas, puntos porcentuales, conteo y probabilidad).
- Capítulo nuevo «Tu saber disciplinar en primaria» (esp-dpri): 4 lecciones y 90 casos (matemáticas, lenguaje, ciencias, sociales).
- Preescolar (esp-pre): 15 → 40 preguntas y lección de actividades rectoras y dimensiones del desarrollo.
- Capítulo nuevo «Casos del orientador» (esp-ori): 3 lecciones y 60 casos (salud mental, protección, permanencia e inclusión).

### Publicación 2 (commit 2ca1637)

- Capítulos nuevos de Química (esp-qui) y Física (esp-fis): 1 lección y 30 preguntas cada uno, visibles solo para esos cargos.
- Sociales 11 → 35; inglés 27 → 52; artes 85 → 107 (plásticas y escénicas); educación física 15 → 30; religión 15 → 29; filosofía 15 → 30; tecnología 15 → 30; economía 9 → 29.
- Reparto parejo de la respuesta correcta en 1.028 preguntas antiguas (se omitieron 8 que dependen del orden).

### Publicación 3 (commit a4da5fb)

- 10 casos de comprensión lectora con texto y 4 preguntas cada uno (circular, informe, columna, artículo del SIEE, relato, datos de matrícula, aviso, texto expositivo, carta, infografía). En el simulacro el texto sale en un recuadro con «pregunta N de 4». Lección nueva con el método. Lectura crítica y razonamiento: 175 → 215 preguntas.
- Tronco común: 108 preguntas reescritas para que la correcta no sea la más larga.

### Publicación 4 (commit 764d2e4)

- Bloques de cada nivel: 172 preguntas reescritas con el mismo fin.
- La correcta ahora es la opción más larga en el 24 a 28 % de las preguntas (antes 46 %), cerca del azar.

### Resultado por nivel (preguntas)

| Nivel | Antes | Ahora |
|---|---|---|
| Preescolar y primaria | 520 | 785 |
| Secundaria y media | 851 | 1.211 |
| Orientador | 431 | 641 |
| Directivos | 562 | 712 |

Todas las preguntas nuevas son situacionales, con la correcta repartida entre A, B, C y D y sin que sea la opción más larga. Probado en navegador por cargo, sin errores.

## 3. Pendiente

1. Corregir el PDF «tu ruta paso a paso (v5)» (los cinco puntos de arriba).
2. Fuentes propias por área (estándares de ciencias 2004, documento 16 de artes, documento 15 de educación física, Guía 30 de tecnología).
3. Unificar en 4 opciones las 286 preguntas de 3.
4. Actualizar los documentos del proyecto con 31.211 vacantes y los precios vigentes.
