# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# TODO 0: crea la carpeta figuras/ si no existe.
#         Pista: dir.create("figuras", showWarnings = FALSE)
dir.create("figuras", showWarnings = FALSE)
# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
#         Pista: read.csv("data/ventas_express.csv"); str(ventas); head(ventas)
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv")
str(ventas)
print(head(ventas))
# ---------------------------------------------------------------------------
# TODO 2: tablas resumen por tienda y por tipo_dia
#         Columnas: n, media, mediana, desv, minimo, maximo.
#         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
#         Pista: group_by(...) |> summarise(n = n(), media = mean(ventas), ...)
# ---------------------------------------------------------------------------
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas)
  )
resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas)
  )
print(resumen_tienda)
print(resumen_tipo)
stopifnot(
  nrow(ventas) == 120,
  all(resumen_tienda$n == 30),
  sum(ventas$tipo_dia == "Laborable") == 80,
  sum(ventas$tipo_dia == "Fin de semana") == 40
)

# ---------------------------------------------------------------------------
# TODO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
#         Pista: levels = resumen_tienda$tienda (después de arrange(desc(mediana)))
#         Convierte tipo_dia en factor con niveles c("Laborable", "Fin de semana").
# ---------------------------------------------------------------------------
orden_tienda <- resumen_tienda |> arrange(desc(mediana)) |> pull(tienda)
  ventas <- ventas |>
    mutate(tienda = factor(tienda, levels = orden_tienda),
           tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana")))
           
# ---------------------------------------------------------------------------
# TODO 4: gráfico de puntos por tienda
#         - geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL)
#         - mediana de cada tienda: stat_summary(fun = median, fun.min = median,
#           fun.max = median, geom = "errorbar", width = 0.5, color = ORO)
#         - labs(title, x = "Tienda", y = "Ventas diarias (USD)")
#         - coord_cartesian(ylim = c(0, 4000)) + theme_minimal()
#         - Guardar "puntos_ventas_tienda".
# ---------------------------------------------------------------------------
p <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL, size = 2) +
  stat_summary(fun = median, fun.min = median, fun.max = median,
               geom = "errorbar", width = 0.5, color = ORO) +
  labs(title = "Ventas diarias por tienda",
       x = "Tienda", y = "Ventas diarias en USD") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
set.seed(123)
guardar(p, "puntos_ventas_tienda")
# ---------------------------------------------------------------------------
# TODO 5: los mismos puntos, coloreados por tipo_dia
#         - aes(color = tipo_dia) + scale_color_manual(values = c("Laborable" = AZUL,
#           "Fin de semana" = ORO))
#         - Leyenda con labs(color = "Tipo de día").
#         - Guardar "puntos_ventas_tipo_dia".
# ---------------------------------------------------------------------------
p <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(aes(color = tipo_dia), width = 0.16, height = 0, alpha = 0.65, size = 2) +
  scale_color_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  labs(title = "Ventas diarias por tienda y tipo de día",
       x = "Tienda", y = "Ventas diarias en USD", color = "Tipo de día") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
set.seed(123)
guardar(p, "puntos_ventas_tipo_dia")
# ---------------------------------------------------------------------------
# TODO 6: histogramas de 10 y 40 intervalos
#         - geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white")
#         - limites <- range(ventas$ventas) para que todos los gráficos sean comparables.
#         - coord_cartesian(xlim = c(0, 4000)).
#         - Guardar "hist_bins10" y "hist_bins40".
# ---------------------------------------------------------------------------
limites <- range(ventas$ventas)
for (b in c(10, 20, 40)) {
  p <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white") +
  coord_cartesian(xlim = c(0, 4000)) +
  labs(title = paste0("Distribución de ventas diarias (", b, ") intervalos"),
       x = "Ventas en USD", y = "Dias") +
  theme_minimal()
  guardar(p, paste0("hist_bins", b))
}
# ---------------------------------------------------------------------------
# TODO 7: histograma elegido (20 intervalos) con media y mediana
#         - geom_vline(xintercept = media, color = ORO) y otra discontinua para la mediana.
#         - subtitle que explique qué línea es cuál.
#         - Guardar "hist_bins20".
# ---------------------------------------------------------------------------
mediana <- median(ventas$ventas)
media <- mean(ventas$ventas)
p <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(bins = 20, boundary = limites[1], fill = AZUL, color = "white") +
  geom_vline(xintercept = media, color = "#F54927", linewidth = 1.2) +
  geom_vline(xintercept = mediana, color = "#732415", linewidth = 1.2, linetype = "dashed") +
  coord_cartesian(xlim = c(0, 4000)) +
  labs(title = "Distribución de ventas diarias (20) intervalos",
       subtitle = "Línea sólida: media; Línea discontinua: mediana",
       x = "Ventas en USD", y = "Dias") +
  theme_minimal()
guardar(p, "hist_bins20")
# ---------------------------------------------------------------------------
# TODO 8: histograma por tipo de día (dos paneles)
#         - aes(x = ventas, fill = tipo_dia) + geom_histogram(bins = 20, ...)
#         - facet_wrap(~ tipo_dia, ncol = 2)
#         - geom_vline con la mediana de cada grupo (data = medianas por tipo).
#         - coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)).
#         - Guardar "hist_por_tipo_dia" (width = 9.2, height = 4).
# ---------------------------------------------------------------------------
mediana_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas))

p <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(bins = 20, boundary = limites[1], color = "white", show.legend = FALSE) +
  geom_vline(data = mediana_tipo, aes(xintercept = mediana),linetype = "dashed", color = "#F54927", linewidth = 0.8) +
  scale_fill_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  labs(title = "Distribución de ventas diarias por tipo de día",
       subtitle = "Línea discontinua: mediana de cada grupo",
       x = "Ventas en USD", y = "Dias") +
  theme_minimal()
guardar(p, "hist_por_tipo_dia", width = 9.2, height = 4)
# ---------------------------------------------------------------------------
# TODO 9: verificación final
#         - Imprime los conteos por bin para 10, 20 y 40 con hist(..., plot = FALSE).
#         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
#         - Confirma que hay 6 gráficos en figuras/.
# ---------------------------------------------------------------------------
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas,
            breaks = seq(limites[1], limites[2], length.out = b + 1),
            plot = FALSE)
  cat("Conteos con", b, "intervalos:\n")
  print(h$counts)
}
print(ventas |> arrange(ventas) |> head(3))
print(ventas |> arrange(desc(ventas)) |> head(3))
graficos <- list.files("figuras", pattern = "\\.png$")
print(graficos)
stopifnot(length(graficos) == 6)

cat("Listo: revisa los gráficos en figuras/\n")