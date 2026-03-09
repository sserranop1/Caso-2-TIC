import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import os

# ── Cargar datos ──────────────────────────────────────────────────────────────
df = pd.read_excel("resultados.xlsx")

matrices  = sorted(df["matriz"].unique(),  key=lambda x: int(x.split("x")[0]))
paginas   = sorted(df["pagina"].unique())
marcos    = sorted(df["marcos"].unique())
politicas = df["politica"].unique()

COLORS = {
    "FIFO":         "#E74C3C",
    "FIFOModified": "#3498DB",
    "LRU":          "#2ECC71",
}
MARKERS = {4: "o", 8: "s", 16: "^"}
LINESTYLES = {4: "-", 8: "--", 16: ":"}

output_dir = "graficas"
os.makedirs(output_dir, exist_ok=True)

# ── Generar 9 gráficas (una por cada par matriz × tamaño_pagina) ──────────────
fig_idx = 1
for mat in matrices:
    for pag in paginas:
        subset = df[(df["matriz"] == mat) & (df["pagina"] == pag)]

        fig, ax = plt.subplots(figsize=(9, 5))

        for pol in politicas:
            for mar in marcos:
                fila = subset[(subset["politica"] == pol) & (subset["marcos"] == mar)]
                if fila.empty:
                    continue
                tasa = fila["tasa_fallos"].values[0]

                # Punto individual con etiqueta (la línea conecta los marcos)
                ax.scatter(
                    mar, tasa,
                    color=COLORS[pol],
                    marker=MARKERS[mar],
                    s=90, zorder=5,
                )

            # Línea que une los marcos para cada política
            datos_pol = (
                subset[subset["politica"] == pol]
                .sort_values("marcos")
            )
            ax.plot(
                datos_pol["marcos"],
                datos_pol["tasa_fallos"],
                color=COLORS[pol],
                linestyle="-",
                linewidth=2,
                label=pol,
            )

        # Eje X con ticks exactos en 4, 8, 16
        ax.set_xticks(marcos)
        ax.set_xticklabels([str(m) for m in marcos], fontsize=11)

        # Formato eje Y en porcentaje
        ax.yaxis.set_major_formatter(mticker.PercentFormatter(xmax=1, decimals=2))
        ax.tick_params(axis="y", labelsize=10)

        ax.set_xlabel("Número de marcos", fontsize=12)
        ax.set_ylabel("Tasa de fallos de página", fontsize=12)
        ax.set_title(
            f"Matriz {mat}  |  Tamaño de página {pag} bytes",
            fontsize=13, fontweight="bold", pad=12,
        )

        # Leyenda para políticas
        handles, labels = ax.get_legend_handles_labels()
        # Leyenda extra para marcadores (marcos)
        marker_handles = [
            plt.Line2D([0], [0], marker=MARKERS[m], color="gray",
                       linestyle="None", markersize=8, label=f"{m} marcos")
            for m in marcos
        ]
        leg1 = ax.legend(handles, labels, title="Política", loc="upper right",
                         fontsize=10, title_fontsize=10)
        ax.add_artist(leg1)
        ax.legend(handles=marker_handles, title="Marcos", loc="upper center",
                  fontsize=9, title_fontsize=9,
                  bbox_to_anchor=(0.5, 1.0), ncol=3)

        ax.grid(axis="y", linestyle="--", alpha=0.5)
        ax.set_facecolor("#F8F9FA")
        fig.tight_layout()

        fname = os.path.join(
            output_dir,
            f"grafica_{fig_idx:02d}_matriz{mat.replace('x','x')}_pag{pag}.png"
        )
        fig.savefig(fname, dpi=150, bbox_inches="tight")
        plt.close(fig)
        print(f"[{fig_idx}/9] Guardada: {fname}")
        fig_idx += 1

print("\n✅ Las 9 gráficas se generaron en la carpeta:", output_dir)