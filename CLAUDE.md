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
- Las reglas de Firestore están en `firestore.rules`, con el mail del dueño como `MAIL_DEL_DUEÑO`. Si cambian, el dueño las pega en Firebase con su mail real. El mail no se escribe en el repo, que es público.
