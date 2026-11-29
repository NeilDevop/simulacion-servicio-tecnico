# Trabajo 2 – Desempeño de Sistemas (INFB8091) – Avance

Simulación de colas con CIW - Servicio técnico de celulares
Avance al 28-11-2026: pasos 1 al 6 terminados.

---

## 1. Problema (Paso 1)

Servicio técnico de celulares en Santiago. En horas de más demanda los equipos se acumulan esperando
a un técnico, y algunas reparaciones fallan en la prueba final y tienen que volver a reparación.

Con la simulación queremos saber cuántos técnicos se necesitan, cuál es la demanda máxima que
aguanta el local y si el negocio da ganancia.

La entidad que hace la fila es el equipo (celular), no la persona: el cliente lo deja y lo retira después.

---

## 2. Red de colas (Paso 2)

```
Llegadas -> [1] Recepción (s=1) -> [2] Reparación (s=3) -> [3] Control y entrega (s=1) -> Salida
                 |                         ^                        |
                 +-- 15% no reparable ---> Salida                   |
                                           +---- 10% falla prueba --+
```

- Nodo 1 – Recepción y diagnóstico: 1 persona.
- Nodo 2 – Reparación: 3 técnicos en paralelo (cumple s >= 3).
- Nodo 3 – Control de calidad y entrega: 1 persona.
- Cumple "2 colas en serie": 1 -> 2 -> 3.

No se puede resolver con las fórmulas del ramo porque tiene:
- Retrabajo (ciclo 3 -> 2).
- Tiempos de servicio no exponenciales (triangular y uniforme).
- Jornada finita: el local abre vacío y cierra a las 19:00, nunca llega a estado estable.

---

## 3. Parámetros (Paso 3)  (unidad: minutos)

| Parámetro | Valor | Justificación |
|---|---|---|
| λ | 1,5 clientes/h = 0,025/min, exponencial | Llegadas independientes sin hora agendada (Poisson). Es ~2 veces el λ de equilibrio (ver paso 4) |
| Nodo 1 | s=1, Triangular(5, 10, 20), media 11,7 | Revisión rápida, a veces se alarga |
| Nodo 2 | s=3, Triangular(20, 40, 120), media 60 | Batería ~20 min, pantalla difícil ~2 h |
| Nodo 3 | s=1, Uniforme(8, 15), media 11,5 | Pruebas + cobro |
| Ruteo | 15% sale desde nodo 1; 10% vuelve de nodo 3 a nodo 2 | Supuesto nuestro, se puede variar en las pruebas |
| T | 540 min (10:00 a 19:00) | Horario del local |
| Réplicas | 30 (un mes de días) | El local parte vacío cada día (simulación terminal), por eso no usamos warm-up |

Usamos triangular porque de cada tarea solo conocemos un mínimo, un valor más común y un máximo, y no
tenemos datos históricos para ajustar otra distribución.

---

## 4. Modelo económico (Paso 4)

Supuestos:
- Precio promedio por reparación: $60.000 (mezcla de baterías, pantallas, pines).
- Repuesto ≈ 45% del precio -> margen $33.000 por reparación (SUPUESTO).
- Lunes a sábado, 26 días/mes, 9 h/día = 234 h/mes.

| Costo mensual | Monto |
|---|---|
| 3 técnicos × $750.000 | $2.250.000 |
| 2 personas (recepción y control) × $600.000 | $1.200.000 |
| Arriendo (SUPUESTO, verificar) | $800.000 |
| Luz, internet, herramientas | $300.000 |
| Total | $4.550.000 |

- Punto de equilibrio: 4.550.000 / 33.000 ≈ 138 reparaciones/mes = 0,59 por hora.
- λ mínimo = 0,59 / 0,85 ≈ 0,70 clientes/hora.
- λ elegido = 1,5 (≈ 13 clientes/día).

Dejamos fuera algunos ingresos y costos: no se cobra diagnóstico al 15% que no se repara, no se cobra
el retrabajo y los sueldos están en bruto, sin cotizaciones del empleador.

Fuentes:
- Precio cambio de pantalla ($50.000 a $200.000): https://www.2x3.cl/p/precios-cambio-pantalla-celular
- Cambio de batería iPhone en servicio autorizado ($54.990 a $79.990 + $9.990 análisis): https://www.meganoticias.cl/tendencias/482130-cuanto-vale-cambiar-bateria-iphone-precio-servicio-tecnico-apple-pdp-14-4-2025.html
- Técnico en reparación de celulares $750.000 (Maipú): https://cl.computrabajo.com/ofertas-de-trabajo/oferta-de-trabajo-de-tecnico-en-reparacion-de-celulares750000maipu-en-santiago-maipu-0EB26CD7611961E261373E686DCF3405
- Sueldo medio técnico en reparación $655.961: https://cl.computrabajo.com/salarios/tecnicoa-en-reparacion
- Sueldo mínimo (base $553.553): https://www.bloomberglinea.com/latinoamerica/chile/la-fecha-para-aumento-del-salario-minimo-en-chile-este-2026-ya-esta-definida/

---

## 5. Código del caso base (Paso 5)

Archivo: `simulacion.py`. Requiere `pip install ciw` (probado con CIW 3.2.7, Python 3.12).

```python
"""
Servicio técnico de celulares - Simulación con CIW
Red: [1] Recepción (s=1) -> [2] Reparación (s=3) -> [3] Control/entrega (s=1)
Unidad de tiempo: minutos
"""
import csv
import os
import statistics

import ciw

# ---------------- PARÁMETROS ----------------
LAMBDA = 1.5 / 60          # 1,5 clientes por hora = 0,025 por minuto
T = 540                    # jornada de 10:00 a 19:00 (9 h)
REPLICAS = 30              # 30 días simulados (un mes)
NOMBRES = ["Recepción", "Reparación", "Control"]


def crear_red(lam=LAMBDA, tecnicos=3):
    return ciw.create_network(
        arrival_distributions=[ciw.dists.Exponential(rate=lam), None, None],
        service_distributions=[
            ciw.dists.Triangular(lower=5, mode=10, upper=20),
            ciw.dists.Triangular(lower=20, mode=40, upper=120),
            ciw.dists.Uniform(lower=8, upper=15),
        ],
        number_of_servers=[1, tecnicos, 1],
        routing=[[0.0, 0.85, 0.0],     # desde 1: 85% a reparación, 15% sale
                 [0.0, 0.00, 1.0],     # desde 2: 100% a control
                 [0.0, 0.10, 0.0]],    # desde 3: 10% vuelve a reparación, 90% sale
    )


def simular_dia(semilla, lam=LAMBDA, tecnicos=3):
    ciw.seed(semilla)
    Q = ciw.Simulation(crear_red(lam, tecnicos))
    Q.simulate_until_max_time(T)
    recs = [r for r in Q.get_all_records() if r.record_type == "service"]

    resultado = {}
    for i, nombre in enumerate(NOMBRES):
        nodo = [r for r in recs if r.node == i + 1]
        if not nodo:
            continue
        wq = statistics.mean(r.waiting_time for r in nodo)
        w = statistics.mean(r.waiting_time + r.service_time for r in nodo)
        tasa = len(nodo) / T                     # atenciones por minuto
        resultado[f"Wq_{nombre}"] = wq
        resultado[f"W_{nombre}"] = w
        resultado[f"Lq_{nombre}"] = tasa * wq    # Ley de Little
        resultado[f"L_{nombre}"] = tasa * w
        resultado[f"rho_{nombre}"] = Q.transitive_nodes[i].server_utilisation

    # Tiempo total en el sistema por equipo (desde que entra hasta que sale)
    por_cliente = {}
    for r in recs:
        entrada, salida = por_cliente.get(r.id_number, (r.arrival_date, r.exit_date))
        por_cliente[r.id_number] = (min(entrada, r.arrival_date), max(salida, r.exit_date))
    resultado["W_sistema"] = statistics.mean(s - e for e, s in por_cliente.values())

    # Equipos terminados = los que salieron desde control
    resultado["reparados"] = sum(1 for r in recs if r.node == 3 and r.destination == -1)
    return resultado


def correr_escenario(lam=LAMBDA, tecnicos=3):
    dias = [simular_dia(semilla, lam, tecnicos) for semilla in range(REPLICAS)]
    resumen = {}
    for clave in dias[0]:
        valores = [d[clave] for d in dias if clave in d]
        media = statistics.mean(valores)
        ic = 2.045 * statistics.stdev(valores) / len(valores) ** 0.5   # IC 95%, t(29)
        resumen[clave] = (media, ic)
    return resumen


if __name__ == "__main__":
    resumen = correr_escenario()
    os.makedirs("resultados", exist_ok=True)
    with open("resultados/caso_base.csv", "w", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["indicador", "media", "ic95"])
        for clave, (media, ic) in resumen.items():
            escritor.writerow([clave, round(media, 3), round(ic, 3)])
            print(f"{clave:20s} {media:8.2f} +/- {ic:.2f}")
```

---

## 6. Resultados del caso base (Paso 6)

λ = 1,5/h, 3 técnicos, 30 réplicas. Media ± IC 95%. Tiempos en minutos.

| Indicador | Recepción | Reparación | Control |
|---|---|---|---|
| Wq | 2,51 ± 0,84 | 1,50 ± 1,02 | 1,18 ± 0,36 |
| W | 14,28 ± 1,01 | 59,28 ± 3,26 | 12,73 ± 0,48 |
| Lq | 0,06 ± 0,02 | 0,04 ± 0,03 | 0,02 ± 0,01 |
| L | 0,35 ± 0,05 | 1,12 ± 0,16 | 0,24 ± 0,04 |
| ρ | 0,28 ± 0,03 | 0,39 ± 0,05 | 0,22 ± 0,03 |

- W sistema: 71,56 ± 5,39 min
- Reparados por día: 9,37 ± 1,43

Observaciones:
- ρ de recepción da 0,28 (teórico 0,29), W de reparación da 59 min (media de la triangular 60) y
  W del sistema da 72 min, que es coherente con que el 85% pasa por las tres etapas, el 15% sale después
  de recepción y el 10% repite reparación.
- ρ de reparación (0,39 vs 0,47), ρ de control (0,22 vs 0,27) y reparados por día (9,4 vs 11,5) salen
  más bajos que el cálculo teórico. Esto pasa porque el local abre vacío y los equipos que llegan en la
  última hora no se alcanzan a terminar antes de las 19:00 (en la práctica se terminan al otro día).
  El cálculo con fórmulas no considera este efecto de inicio y cierre de la jornada.
- Con los reparados simulados: 9,37 × 26 ≈ 244 reparaciones al mes, margen ≈ $8,05 M, costos $4,55 M,
  utilidad ≈ $3,5 M al mes.
- Con λ = 1,5 el sistema tiene holgura: ninguna estación pasa de ρ = 0,4 y las esperas son cortas.

---

## 7. Pendiente

| Paso | Qué hacer | Tiempo aprox. |
|---|---|---|
| 7. Prueba de carga | Agregar función que suba λ (1,5 -> 2 -> 2,5 -> 3 -> ...) y guarde tabla. Encontrar el λ máximo (cuando ρ de reparación se acerca a 1 o Wq se dispara) y el cuello de botella | 40 min |
| 8. Mejora | Proponer mejora (ej. 4.º técnico, reducir retrabajo), resimular con `correr_escenario(lam, tecnicos=4)`, comparar antes/después en tiempos y en plata | 40 min |
| Gráficos | Wq y ρ vs λ, comparación caso base vs mejora | 30 min |
| README.md | Problema, red, parámetros, economía, resultados (basado en este archivo) | 30 min |
| prompts.md | Detalle de los prompts usados (entregable obligatorio) | 20 min |
| Presentación | Problema, decisiones de diseño, evidencia de requisitos, justificación. Exponen todos | 2–3 h |

Entrega: jueves 3 de diciembre 2026, 23:59. Presentaciones: viernes 4 o martes 8 de diciembre.
