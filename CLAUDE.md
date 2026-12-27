# Notas para trabajar en este repo

Todo está explicado en `LEEME.md`. Lo más importante para no romper nada:

- **El cifrado de `material/` se hace por tandas, solo cuando el dueño lo pide** (por ejemplo, al terminar una materia). En el trabajo de todos los días se suman y cambian archivos de `material/` sin cifrar, como siempre, y no se corre `cifrar.js` para no gastar tiempo ni tokens. Ver «Archivos cifrados» en `LEEME.md`.
- **Cuando el dueño pide cifrar:**
  - Los originales van al repo privado `mascuka/UTN---Sistemas-originales`. Hay que clonarlo al lado, en `../UTN---Sistemas-originales`, y la app de Claude en GitHub tiene que tener acceso a ese repo.
  - `node herramientas/cifrado/cifrar.js --revisar` muestra qué quedó sin cifrar.
  - `node herramientas/cifrado/cifrar.js` cifra lo nuevo o cambiado y guarda el original en el repo privado.
  - Después se hace commit y push en los dos repos.
  - Para usar las herramientas con archivos ya cifrados: `node herramientas/cifrado/cifrar.js --abrir`.
- No hay que cambiar ni crear las llaves: la privada está solo en Firebase (`llaves/archivos`); para cifrar alcanza con la pública (`cifrado/publica.json`). El service worker (`sw.js`) abre igual los archivos cifrados y los que no.
- **El material se elige; no se acumula.** El dueño pasa todo lo que tiene, con mucho repetido o que no sirve. La idea es tener los menos archivos posibles, pero que con eso se entienda todo y se apruebe:
  - Antes de subir, comparar lo que trata lo mismo (dos resúmenes, un libro y un apunte, filminas repetidas) y quedarse con el que lo explica más claro y más corto. Lo otro se descarta, aunque sea más completo.
  - Si un tema está repartido en muchas hojas que dicen lo mismo, conviene armar un solo archivo que lo explique bien.
  - Se prefiere lo que se lee rápido (50 hojas claras antes que un libro entero).
  - Después vienen el quiz, el banco de preguntas y lo que ayude a practicar.
  - Al terminar, contarle en una lista corta qué quedó, qué se descartó y por qué.
- **Los trabajos prácticos van siempre, en una parte aparte.** Los TP, laboratorios, exposiciones y demás entregables sirven de base para quien curse después, aunque el dueño no los mencione (no se acuerda de todo lo que pasa). Van en su propia parte, «Trabajos prácticos», al lado de los parciales (1º Parcial, 2º Parcial, Trabajos prácticos y, si hay, Final), nunca adentro de un parcial. Si hay resolución, va la resuelta, sin nombres, legajos ni mails del grupo. Excepción: si el TP fue la instancia evaluadora en lugar de un parcial (como en Legislación 2024, donde el 2º parcial fue un TP), va adentro de ese parcial, en su sección Parciales.
- **Antes de descartar algo por «copia» o «repetido», mirar qué tiene adentro:** a veces la copia es la versión resuelta.
- **Parciales y finales de cualquier materia: en papel, resueltos a mano encima, una página por examen** (el modelo es SSL, `ssl_papel.py`). Si se ve solo una resolución con estilo de IA, la gente la ignora. Por cada examen:
  1. Cuando un PDF junta **varios exámenes** (como SSL): **una sola página del alto que haga falta por examen** (nunca un examen partido entre hojas), arriba la hoja y abajo, después de una línea punteada, el desarrollo; el examen siguiente arranca en otra página. Cuando el PDF es **un solo examen** (como DSI, un archivo por parcial), está bien en hojas separadas: la hoja anotada y después cada parte de la resolución en su hoja (la máquina de estados en una, la secuencia en otra).
  2. **Lo más fiel posible a lo que se entregó, pero legible.** La hoja tal como la entrega la cátedra (encabezado, tabla de consignas, puntajes, tipografía, **los mismos colores, negritas, cursivas y subrayados**), pasada en limpio. Nunca la foto ni el escaneo: se transcribe completa. Si el examen fue en el **aula virtual**, se rehace la página como se ve ahí (el bloque «Información» con el enunciado, cada pregunta en su recuadro «Pregunta N», el cuadro de «Respuesta:» para completar, las opciones con su círculo), sin los datos del intento ni la corrección del campus; el modelo es el 1º parcial de AED (`aed_parciales.py`).
  3. Encima, resuelta a mano (letra manuscrita en azul): la opción correcta **encerrada** (o con la cruz en el cuadro, si la hoja pide marcar así); lo que se completa, **escrito a mano adentro del cuadro o del espacio que deja la hoja**; en las consignas con ítems, la respuesta **debajo de cada ítem**; las tablas para completar, **completadas a mano**; lo que entra, escrito entero; resaltador en lo que pide la consigna (nunca en una opción). Lo que no entra queda como idea o resultado corto con «(sigue atrás)».
  4. El desarrollo, con el mismo aspecto de hoja (número y puntaje, rótulo a), b)… en cada figura o tabla): solo grafos, tablas y pasos largos, **sin repetir** lo que ya está escrito arriba.
  5. Si algo estaba mal (la clave de la cátedra, la hoja de un alumno), va directamente lo correcto. Nada de notas de corrección («ojo», «el docente marcó»), comentarios sobre el formato («primero el examen…»), «Comprobado con…» ni frases cortadas con «…».
  Herramientas: `ssl_papel.py` (`repartir()` decide qué va en la hoja y qué al desarrollo; `a_pdf_largo()` arma la página larga), `herramientas/quiz/anotar.py` (anotaciones sobre un PDF) y `dsi_parciales_papel.py`.
- Las reglas de Firestore están en `firestore.rules`, con el mail del dueño como `MAIL_DEL_DUEÑO`. Si cambian, el dueño las pega en Firebase con su mail real. El mail no se escribe en el repo, que es público.
