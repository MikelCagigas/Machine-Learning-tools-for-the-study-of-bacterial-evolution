# Network definition ----
dbn_generator <- function(path, file, structure_type){
    # Time labels
    df_t1 <- matrix_prep(path, file)

    cols_originales <- colnames(df_t1)
    # Current observation
    colnames(df_t1) <- paste0(cols_originales, "_t1")

    # Previous observation
    df_t0 <- df_t1 %>% 
        mutate(across(everything(), dplyr::lag))

    colnames(df_t0) <- paste0(cols_originales, "_t0")

    # Combined table
    datos_dbn <- bind_cols(df_t0, df_t1)

    # The first row has no preceding observation.

    datos_dbn <- drop_na(datos_dbn)

    # Excluded edges
    variables_red <- colnames(datos_dbn)
    nodos_t0 <- grep("_t0$", variables_red, value = TRUE)
    nodos_t1 <- grep("_t1$", variables_red, value = TRUE)

    # An edge cannot run from a later observation to an earlier one.

    mi_blacklist <- as.data.frame(crossing(from = nodos_t1, to = nodos_t0))
    
    # Required edges

    nombres_base <- gsub("_t0$", "", nodos_t0)

    mi_whitelist <- data.frame(
    from = paste0(nombres_base, "_t0"),
    to   = paste0(nombres_base, "_t1")
    )
    
    # Required edges present in the table
    mi_whitelist_limpia <- mi_whitelist[mi_whitelist$from %in% variables_red & 
                                        mi_whitelist$to %in% variables_red, ]
    # Excluded edges present in the table
    mi_blacklist_limpia <- mi_blacklist[mi_blacklist$from %in% variables_red & 
                                            mi_blacklist$to %in% variables_red, ]
    # Network estimates
    
    # Bootstrap results
    datos_dbn <- droplevels(datos_dbn)
    if (structure_type == "tabu") {
        fuerza_arcos <- boot.strength(datos_dbn, 
                                R = 200, 
                                algorithm = "tabu", 
                                algorithm.args = list(whitelist = mi_whitelist_limpia, 
                                                        blacklist = mi_blacklist_limpia, 
                                                        score = "bic"))
    } else if (structure_type == "iamb"){
        fuerza_arcos <- boot.strength(datos_dbn, 
                                        R = 200, 
                                        algorithm = "iamb", 
                                        algorithm.args = list(whitelist = mi_whitelist_limpia, 
                                                                blacklist = mi_blacklist_limpia, 
                                                                test = "mi"))
    }

    # Averaged network

    red_promediada <- averaged.network(fuerza_arcos)
    return_list <- list(dbn <- red_promediada,
                    whitelist <- mi_whitelist_limpia)
    return (return_list)
}

# Edge table ----
drop_redundant <- function(red_dinamica, whitelist, save_df = FALSE, pob_name = "") {

    # Remove the imposed edges from the display.
    for (i in 1:nrow(whitelist)) {
        origen <- whitelist$from[i]
        destino <- whitelist$to[i]

        red_dinamica <- drop.arc(red_dinamica, from = origen, to = destino)
    }
    # Remaining edges
    arcos_red <- arcs(red_dinamica)
    # Consistent ordering for duplicate detection
    arcos_ordenados <- t(apply(arcos_red, 1, sort))

    arcos_unicos <- unique(arcos_ordenados)

    # An empty network has no edge table.
    if (dim(arcos_unicos)[1] == 0) {
        return (NULL)
    }

    # Table for display
    arcos_unicos_df <- as.data.frame(arcos_unicos, stringsAsFactors = FALSE)
    colnames(arcos_unicos_df) <- c("Nodo_1", "Nodo_2")

    if (save_df == TRUE ){
        ruta_archivo <- file.path(output_dir("dbn", "edges"), paste0(pob_name, ".csv"))
        write.csv(arcos_unicos_df, file = ruta_archivo)
        }

    return (arcos_unicos_df)
}

# Summary table ----
main_muts_selector <- function(muts_df, main_genes, pob_name) {

    # No table to report
    if (is.null(muts_df) == TRUE) {
        return (NULL)
    }

    mut_list <- union(muts_df$Nodo_1, muts_df$Nodo_2)
    # Names without the time suffix
    mut_list <- gsub("_t[01]$", "", mut_list)

    temp <- read.csv(file.path(project_root, "data", "categorized_genoma.tsv"), sep = "\t")
    # Corresponding reference rows
    temp <- temp[temp$Categoria %in% main_genes, ]
    return_df <- data.frame(Mutacion = c(), Categoria = c())

    for (i in 1:length(mut_list)) {
        mut <- mut_list[i]

        mut_pos <- strsplit(mut, split = ":")[[1]][2]

        for (j in 1:nrow(temp)) {
            fila <- temp[j,]
            start <- fila$Start
            end <- fila$End
            if (start <= mut_pos & mut_pos <= end) {
                return_df <- rbind(return_df, data.frame(Mutacion = mut, Categoria = fila$Categoria))
                break # One category per record
            }
        }
    }
    ruta <- file.path(output_dir("dbn", "summaries"), paste0(pob_name, ".csv"))
    write.csv(return_df, file = ruta)
    return (return_df)

}
