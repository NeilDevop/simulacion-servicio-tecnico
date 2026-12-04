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

---

## Sesión 2 – 02 y 03-12-2026 (Neil): revisión, correcciones e informe

### Prompt 1 – Revisión con la rúbrica (resumido)
> Revisa el repositorio y el informe según la rúbrica del Trabajo 2.

**Qué hizo la IA:** comparó los entregables con cada punto de la rúbrica. También ejecutó el código
en copias limpias y comprobó que los CSV se podían reproducir.

**Qué decidimos:** corregir los problemas técnicos antes de entregar. Dejamos pendiente confirmar
si los $60.000 incluían IVA.

### Prompt 2 – Validación técnica (resumido)
> Valida a fondo el código, los valores y su relación con el informe.

**Qué hizo la IA:** encontró errores en el turno de media jornada y en los cálculos de W, L y Lq.
Además, detectó conclusiones que no estaban respaldadas por los resultados.

**Qué decidimos:** corregir el modelo, regenerar los resultados y revisar nuevamente todas las
cifras del informe.

### Prompt 3 – Comprobación final (resumido)
> Comprueba si las correcciones dejan el trabajo listo para la rúbrica.

**Qué hizo la IA:** volvió a ejecutar los scripts con CIW 3.2.7 y Python 3.11 y 3.13. Confirmó que
el código corregido reproduce los resultados y preparó el archivo `etapas.py`.

**Qué decidimos:** usar los resultados corregidos y presentar al grupo los puntos que aún requerían
una decisión.

### Prompt 4 – Pull request (resumido)
> Sube las correcciones como un pull request al repositorio de Álvaro.

**Qué hizo la IA:** creó el pull request #6 desde el fork de Neil con seis commits separados por
tipo de cambio.

**Qué decidimos:** enviar las correcciones para revisión de Álvaro, sin fusionarlas directamente.

### Prompt 5 – Actualización del informe (resumido)
> Actualiza el informe y verifica que coincida con el repositorio.

**Qué hizo la IA:** corrigió textos, tablas y figuras en Google Docs. Luego comparó las cifras del
documento con las del README actualizado.

**Qué decidimos:** mantener el informe y el repositorio alineados antes de compartirlos con el grupo.

---

## Sesión 3 – 03-12-2026 (Neil): presentación y defensa

### Prompt 1 – Crear la presentación (resumido)
> Crea una presentación clara, bonita y alineada con el informe y la rúbrica.

**Qué hizo la IA:** preparó 27 diapositivas con la identidad visual de la UTEM. Incluyó notas para
la exposición y relacionó cada parte con la rúbrica.

**Qué decidimos:** usar el informe corregido como fuente única para las cifras y conclusiones.

### Prompt 2 – Exportar el archivo (resumido)
> Deja la presentación lista para descargar en PDF.

**Qué hizo la IA:** exportó la presentación y verificó que las diapositivas se vieran completas.
También comprobó que el orden siguiera el desarrollo del trabajo.

**Qué decidimos:** usar el PDF como respaldo para la defensa.

### Prompt 3 – Revisar la defensa (resumido)
> Revisa la duración y dime qué falta para la defensa.

**Qué hizo la IA:** estimó una duración de 24 minutos y propuso acortar el guion. Además, preparó
una lista de preguntas y temas que el grupo debía dominar.

**Qué decidimos:** reducir la explicación para dejar tiempo a las preguntas del profesor.

---

## Sesión 4 – 28-11-2026 (Gabriel): problema, red y parámetros

### Prompt 1 – Definir el problema (reconstruido)
> Describe el problema real del servicio técnico y el objetivo de la simulación.

**Qué hizo la IA:** redactó una descripción breve del servicio y de la acumulación de equipos en
horas de alta demanda.

**Qué decidimos:** simular el equipo que deja cada cliente y medir cuántos técnicos se necesitan.

### Prompt 2 – Diseñar la red de colas (reconstruido)
> Modela recepción, reparación y control como una red de colas.

**Qué hizo la IA:** propuso tres estaciones en serie, tres técnicos en reparación y un retorno desde
control cuando una reparación falla.

**Qué decidimos:** usar la ruta recepción → reparación → control, con salida de equipos no reparables
y retrabajo desde control.

### Prompt 3 – Justificar los parámetros (reconstruido)
> Propón valores simples para λ, μ y T, y justifica cada uno.

**Qué hizo la IA:** organizó las tasas de llegada, los tiempos de servicio y la jornada de nueve
horas en una tabla.

**Qué decidimos:** usar λ = 1,5 clientes/h, tiempos triangulares o uniformes y T = 540 minutos.

---

## Sesión 5 – 28 y 29-11-2026 (Ian): economía, implementación y caso base

### Prompt 1 – Modelo económico (reconstruido)
> Calcula los costos, la utilidad y el punto de equilibrio del servicio técnico.

**Qué hizo la IA:** ordenó los sueldos, el arriendo, los gastos y el margen por reparación. Luego
calculó la demanda mínima para cubrir los costos.

**Qué decidimos:** trabajar con un margen de $33.000 por reparación y un costo mensual de $4.550.000.

### Prompt 2 – Implementar en CIW (reconstruido)
> Crea en Python y CIW la red de colas definida por el grupo.

**Qué hizo la IA:** construyó las distribuciones, los servidores y la matriz de ruteo. También dejó
semillas fijas para repetir la simulación.

**Qué decidimos:** usar CIW 3.2.7 y separar la creación de la red del cálculo de resultados.

### Prompt 3 – Simular el caso base (reconstruido)
> Simula 30 réplicas y resume W, Wq, L, Lq y utilización.

**Qué hizo la IA:** ejecutó el caso base y resumió los indicadores con su media e intervalo de
confianza del 95%.

**Qué decidimos:** usar estos resultados como referencia para la prueba de carga y las mejoras.

---

## Pasos 1 a 6 y otras sesiones

Los prompts de Gabriel e Ian se reconstruyeron de forma breve a partir de las tareas del proyecto.
Cada integrante debe reemplazarlos si conserva el texto original de sus conversaciones con la IA.
Si alguna parte se hizo sin IA, debe indicarse expresamente en esta sección.
