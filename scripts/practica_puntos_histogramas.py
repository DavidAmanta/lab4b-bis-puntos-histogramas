# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")
    print("====Forma y tipos====")
    print(ventas.shape)
    print(ventas.dtypes)
    print("====Primeras filas====")
    print(ventas.head())
    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
    resument_tienda=(ventas.groupby("tienda")["ventas"]
                     .agg(["count", "mean", "median", "std", "min", "max"])
                     .sort_values("median", ascending=False)
                     .round(1)
                    )
    
    resumen_tipo = (ventas.groupby("tipo_dia")["ventas"]
                    .agg(["count", "mean", "median", "std", "min", "max"])
                    .sort_values("median", ascending=False)
                    .round(1)
                   )

    print("====Resumen por tienda====")
    print(resument_tienda)
    print("====Resumen por tipo de día====")
    print(resumen_tipo)

    print("====Global====")
    print(ventas["ventas"].agg(["count", "mean", "median", "std", "min", "max"]).round(1))

    assert len(ventas) == 120
    assert (resument_tienda["count"] == 30).all()
    assert resumen_tipo.loc["Laborable", "count"] == 80
    assert resumen_tipo.loc["Fin de semana", "count"] == 40

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
    orden = (ventas.groupby("tienda")["ventas"]
             .median()
             .sort_values(ascending=False)
             .index.to_list()
            )

    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)
    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x + jitter, ventas["ventas"], s=30,color=AZUL, alpha=0.65,edgecolor="white", linewidth=0.4)
    medianas = ventas.groupby("tienda")["ventas"].median().loc[orden]
    posiciones = np.arange(len(orden))
    ax.hlines(medianas, posiciones - 0.25, posiciones + 0.25, color=ORO, linewidth=2.5,
              label="Mediana", zorder=3)
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda - piloto express (30 dias)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend()
    guardar(fig, "puntos_ventas_tienda")
    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    colores = ventas["tipo_dia"].map({"Laborable": AZUL, "Fin de semana": ORO})
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x + jitter, ventas["ventas"], s=30, c=colores, alpha=0.65, edgecolor="white", 
               linewidth=0.4) 
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de dia")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    marcas = [Line2D([], [], marker="o", linestyle="", color=color, label=grupo)
              for grupo, color in [("Laborable", AZUL), ("Fin de semana", ORO)]]
    ax.legend(handles=marcas, title="Tipo de día")
    guardar(fig, "puntos_ventas_tipo_dia")
    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())
    media, mediana = valores.mean(), valores.median()
    for bins in [10, 20, 40]:
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(valores, bins=bins, range=limites, color=AZUL, edgecolor="white") 
        ax.axvline(media, color="#F54927", linewidth=1.8, label=f"Media: {media:,.0f} USD")
        ax.axvline(mediana, color="#732415", linewidth=1.8, label=f"Mediana: {mediana:,.0f} USD", linestyle="--")
        ax.set_title(f"Distribución de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias en USD")
        ax.set_ylabel("Dias")
        ax.legend(loc = "upper right")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")
    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
    for ax, grupo, color in zip(axes, ["Laborable", "Fin de semana"], [AZUL, ORO]):
        datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
        ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(datos.median(), color="#732415", linewidth=1.2, linestyle="--")
        ax.set_title(f"{grupo} (n={len(datos)})")
        ax.set_xlabel("Ventas diarias en USD")
        axes[0].set_ylabel("Días")
        axes[0].set_xlim(0, 4000)
        fig.suptitle("Ventas diarias por tipo de dia (20 intervalos)", fontsize=12)
    guardar(fig, "hist_por_tipo_dia")
    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
    for bins in [10, 20, 40]:
        conteos, _ = np.histogram(valores, bins=bins, range=limites)
        print(f"====Conteos con {bins} intervalos====")
        print(conteos)
    print("====3 valores más bajos====")
    print(ventas.nsmallest(3, "ventas"))
    print("====3 valores más altos====")
    print(ventas.nlargest(3, "ventas"))
    graficos = sorted(archivo.name for archivo in SALIDA.glob("*.png"))
    print(graficos)
    assert len(graficos) == 6

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()