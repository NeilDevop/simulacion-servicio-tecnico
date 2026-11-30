# Detalle de prompts usados

Entregable obligatorio del Trabajo 2. Se registran los prompts en el orden en que se usaron, la
herramienta y qué se hizo con la respuesta.

**Herramienta:** Claude (Anthropic), modelo Claude Opus 5.5, con acceso a la carpeta del ramo y a una
terminal para correr el código.

> Cada integrante debe agregar aquí los prompts que usó en su parte (pasos 1 a 6 y presentación).

---

## Sesión 1 – 29-11-2026 (Álvaro): revisión del avance, prueba de carga, mejoras e informe

### Prompt 1 – Revisión del avance y ruta de trabajo
> tengo que resolver el siguiente trabajo, tienes las clases en la carpeta de contexto que te di,
> aunque puede que falten algunas cosas, además mis compañeros avanzaron y llevan lo siguiente,
> dijeron algo de descargar "ciw", de las cosas que dijo el profesor eran: -python ciw
> -problemática: 2 colas serie, 3 paralelo -debe repasar un problema real - no resuelto por fórmula
> -definir y justificar parámetros (mu, lambda), T -modelar y obtener datos (simular) T, M, Ty, My
> -definir y justificar mejoras -simular nuevo escenario. dicho esto, tengo que descargar ciw, y para
> lo demás comprueba qué es lo que se lleva actualmente y definir una ruta para comenzar a trabajar
> e ir dejándolo listo

Adjuntos: enunciado del Trabajo 2 (PDF) y `avance_trabajo2.md` (pasos 1 a 6 del grupo).

**Qué hizo la IA:** leyó el enunciado, instaló CIW 3.2.7 y corrió el código del grupo (reprodujo
exactamente los resultados del paso 6), cruzó los requisitos con el avance e hizo un barrido rápido
de λ. Detectó que (1) con un modelo de un día ρ nunca llega a 1, así que el límite hay que medirlo
con los equipos pendientes al cierre, y (2) agregar un 4.º técnico con λ = 1,5 no se justifica
porque ρ = 0,39.

**Qué decidimos:** medir el límite con dos modelos (un día y mes continuo de 26 días).

### Prompts 2 a 5 – Repositorio GitHub y ramas
> ahora creé la carpeta trabajo 2, para inicializarla en github cómo era?
>
> para ingresar el .md de mi compañero cómo lo hago?
>
> ahora cuáles son los pasos a seguir, y lo ideal sería ir trabajando en ramas para ir teniendo ordenado

**Qué hizo la IA:** dio los comandos de `git init`, `remote` y `push`, y los corrigió cuando se
corrieron en Git Bash en vez de PowerShell. Propuso una rama por paso (`feature/caso-base`,
`feature/prueba-carga`, `feature/mejoras`, `feature/graficos`, `docs/readme-prompts`) con Pull
Request a `main`.

### Prompt 6 – Desarrollo de pasos 7 y 8, gráficos e informe
> comienza con el trabajo, puedes hacer el pip install de ciw también e ir registrando todo con
> pantallazos de los resultados obtenidos para ir haciéndolo de la manera correcta e ir redactando
> el informe con las partes que van en cada sección

**Qué hizo la IA:**
- Generalizó `simulacion.py` (número de servidores por estación, retrabajo, técnico de media jornada
  con `ciw.Schedule`) sin cambiar los resultados del caso base, y agregó `simular_mes()`.
- Encontró que `server_utilisation` de CIW cuenta dos veces el servicio en curso al simular por tramos
  (ρ = 1,05). Lo reemplazó por un cálculo desde los registros y verificó que coincide con CIW en el
  modelo de un día.
- Escribió `prueba_carga.py`, `mejoras.py`, `graficos.py` y `generar_capturas.py`, los corrió y
  redactó el `README.md` con las cifras de los CSV.

**Revisión del grupo:** pendiente. Verificar los supuestos marcados como SUPUESTO (sueldo de media
jornada, retrabajo 3% sin costo) y los criterios del límite de operación (≥ 70% entregado el mismo
día, pendientes que no crecen).
