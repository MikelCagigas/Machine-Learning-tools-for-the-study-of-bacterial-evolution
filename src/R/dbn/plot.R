# Original network layout and PDF output ----
plot_red <- function(red_dinamica, nom_poblacion){
    nodos <- nodes(red_dinamica)
    nodos_t0 <- grep("_t0$", nodos, value = TRUE)
    nodos_t1 <- grep("_t1$", nodos, value = TRUE)

    # Graph layout
    pp <- graphviz.plot(red_dinamica, 
                layout = "dot", # Directed layout
                shape = "ellipse",
                highlight = list(
                    # Earlier nodes in blue
                    nodes = nodos_t0, fill = "lightblue",
                    # Current nodes in green

                    col = "black"
                ),
                main = paste("DBN de", nom_poblacion))

    # Node colours
    nodeRenderInfo(pp)$fill[nodos_t0] <- "lightblue"
    nodeRenderInfo(pp)$fill[nodos_t1] <- "lightgreen"

    figure_path <- file.path(output_dir("dbn", "figures"), paste0(nom_poblacion, ".pdf"))
    pdf(figure_path, width = 15, height = 10)
    # Render the figure
    renderGraph(pp)
    dev.off()
}
