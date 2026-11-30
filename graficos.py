"""
Gráficos para el informe y la presentación. Lee los CSV de resultados/ y guarda PNG en graficos/.
Ejecutar después de prueba_carga.py y mejoras.py:  python graficos.py
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

# Paleta categórica (orden fijo) y tintas de texto
AZUL, NARANJA, AQUA, AMARILLO = "#257de0", "#f47230", "#00b894", "#f2a600"
TEXTO, TEXTO2, GRILLA = "#191919", "#666666", "#e6e6e6"
LAMBDA_MAX = 3.18   # capacidad teórica de reparación con 3 técnicos (clientes/h)

plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": GRILLA, "axes.labelcolor": TEXTO2,
    "xtick.color": TEXTO2, "ytick.color": TEXTO2, "axes.grid": True,
    "grid.color": GRILLA, "grid.linewidth": 0.8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 13,
    "axes.titlecolor": TEXTO, "lines.linewidth": 2, "legend.frameon": False,
    "figure.dpi": 150,
})


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def col(filas, k):
    return [float(f[k]) for f in filas]


def linea_lambda_max(ax):
    ax.axvline(LAMBDA_MAX, color=TEXTO2, linestyle="--", linewidth=1)
    ax.text(LAMBDA_MAX + 0.05, 0.04, "capacidad teórica\nreparación 3,18/h",
            color=TEXTO2, fontsize=9, va="bottom", transform=ax.get_xaxis_transform())


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(f"graficos/{nombre}.png", bbox_inches="tight")
    plt.close(fig)
    print(f"graficos/{nombre}.png")


def fig_rho(mes):
    lam = col(mes, "lambda_h")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for k, nombre, color in [("rho_Reparación", "Reparación (s=3)", AZUL),
                             ("rho_Recepción", "Recepción (s=1)", NARANJA),
                             ("rho_Control", "Control (s=1)", AQUA)]:
        ax.plot(lam, col(mes, k), color=color, marker="o", markersize=5, label=nombre)
    ax.axhline(1, color=TEXTO2, linewidth=1)
    ax.set_ylim(0, 1.08)
    linea_lambda_max(ax)
    ax.set_xlabel("λ (clientes por hora)")
    ax.set_ylabel("ρ (utilización)")
    ax.set_title("Utilización por estación al subir la demanda (mes continuo, 3 técnicos)")
    ax.legend(loc="lower right", bbox_to_anchor=(1, 0.12))
    guardar(fig, "01_rho_vs_lambda")


def fig_wq(dia, mes):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(col(mes, "lambda_h"), col(mes, "Wq_Reparación"), color=AZUL, marker="o",
            markersize=5, label="Mes continuo (pendientes pasan al otro día)")
    ax.plot(col(dia, "lambda_h"), col(dia, "Wq_Reparación"), color=NARANJA, marker="o",
            markersize=5, label="Un día (abre vacío)")
    ax.set_yscale("log")
    linea_lambda_max(ax)
    ax.set_xlabel("λ (clientes por hora)")
    ax.set_ylabel("Wq reparación (minutos, escala log)")
    ax.set_title("Espera en reparación: el modelo de un día no muestra la saturación")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
    ax.legend(loc="upper left")
    guardar(fig, "02_wq_reparacion_vs_lambda")


def fig_pendientes(curvas):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    elegidos = {2.5: AZUL, 3.0: NARANJA, 3.25: AQUA, 3.5: AMARILLO}
    for fila in curvas:
        lam = float(fila["lambda_h"])
        if lam not in elegidos:
            continue
        texto = f"{lam:g}".replace(".", ",")
        valores = [float(fila[f"dia_{d}"]) for d in range(1, 27)]
        ax.plot(range(1, 27), valores, color=elegidos[lam], label=f"λ = {texto}/h")
        ax.text(26.4, valores[-1], f"{texto}/h", color=TEXTO2, fontsize=9, va="center")
    ax.set_xlim(1, 28.5)
    ax.set_xlabel("Día hábil del mes")
    ax.set_ylabel("Equipos en el local al cierre")
    ax.set_title("Equipos pendientes al cierre de cada día (3 técnicos)")
    ax.legend(loc="upper left")
    guardar(fig, "03_pendientes_por_dia")


def fig_mismo_dia(mes):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(col(mes, "lambda_h"), col(mes, "pct_mismo_dia"), color=AZUL, marker="o", markersize=5)
    ax.set_ylim(0, 100)
    linea_lambda_max(ax)
    ax.set_xlabel("λ (clientes por hora)")
    ax.set_ylabel("% de equipos entregados el mismo día")
    ax.set_title("Equipos reparados que se entregan el mismo día (3 técnicos)")
    guardar(fig, "04_pct_mismo_dia_vs_lambda")


def fig_mejoras(mejoras, esc, nombre):
    filas = [f for f in mejoras if f["escenario"] == esc]
    etiquetas = [f["alternativa"] for f in filas][::-1]
    fig, axes = plt.subplots(1, 3, figsize=(13, 0.55 * len(filas) + 1.6), sharey=True)
    for ax, k, titulo, fmt in [
        (axes[0], "W_sistema", "W sistema (min)", "{:.0f}"),
        (axes[1], "pct_mismo_dia", "% entregado mismo día", "{:.0f}%"),
        (axes[2], "utilidad", "Utilidad mensual ($ millones)", "{:.2f}"),
    ]:
        valores = [float(f[k]) / (1e6 if k == "utilidad" else 1) for f in filas][::-1]
        ax.set_axisbelow(True)
        ax.barh(etiquetas, valores, color=AZUL, height=0.6)
        for y, v in enumerate(valores):
            ax.text(v, y, " " + fmt.format(v).replace(".", ","), va="center", fontsize=9, color=TEXTO)
        ax.set_title(titulo, fontsize=11)
        ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(valores) * 1.25)
    lam = filas[0]["lambda_h"].replace(".", ",")
    fig.suptitle(f"Escenario {esc} (λ = {lam} clientes/h): comparación de alternativas",
                 fontweight="bold", color=TEXTO)
    guardar(fig, nombre)


if __name__ == "__main__":
    os.makedirs("graficos", exist_ok=True)
    dia = leer("resultados/carga_dia.csv")
    mes = leer("resultados/carga_mes.csv")
    fig_rho(mes)
    fig_wq(dia, mes)
    fig_pendientes(leer("resultados/carga_mes_curvas.csv"))
    fig_mismo_dia(mes)
    mejoras = leer("resultados/mejoras.csv")
    fig_mejoras(mejoras, "A", "05_mejoras_escenario_A")
    fig_mejoras(mejoras, "B", "06_mejoras_escenario_B")
