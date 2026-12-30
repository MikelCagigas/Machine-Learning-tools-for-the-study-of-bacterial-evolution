bart_workflow <- function(df, k_fold = 7, order_ranking, n_trees, k_bart) {
  bart_df <- mat_cleaning(df)
  pob_name <- tools::file_path_sans_ext(basename(df))
  print(pob_name)
  k_fold <- k_fold
  pliegues <- sample(rep(1:k_fold, length.out = nrow(bart_df)))

  # Model comparison grid
  hiper_grid <- expand.grid(
    n.trees  = n_trees,
    k        = k_bart
  )

  # Evaluation function

  evaluar_cv_completa <- function(n.trees, k, order_ranking) {

    predicciones_cv <- numeric(nrow(bart_df))
    nombres_mutaciones <- setdiff(colnames(bart_df), "fitness")
    importancia_acumulada <- numeric(length(nombres_mutaciones))
    names(importancia_acumulada) <- nombres_mutaciones
    r_cuadrado_test <- numeric(k_fold)

    for (i in 1:k_fold) {
      indices_test <- which(pliegues == i)
      df_train <- bart_df[-indices_test, ]
      df_test  <- bart_df[indices_test, ]

      m <- ncol(bart_df)
      y_train <- df_train$fitness
      X_train <- as.matrix(df_train[, -m])
      X_test  <- as.matrix(df_test[, -m])
      y_test  <- df_test$fitness

      # BART fit
      modelo_bart <- bart(
        x.train = X_train, y.train = y_train, x.test = X_test,
        ntree = n.trees, k = k,
        ndpost = 1000, nskip = 500,
        nthread = 4,
        verbose = FALSE
      )

      y_pred_test <- modelo_bart$yhat.test.mean
      predicciones_cv[indices_test] <- y_pred_test

      # Variable importance
      conteos <- colMeans(modelo_bart$varcount)
      importancia_iteracion <- conteos / sum(conteos)
      importancia_acumulada <- importancia_acumulada + importancia_iteracion

      # R-squared
      sse_test <- sum((y_test - y_pred_test)^2)
      sst_test <- sum((y_test - mean(y_test))^2)
      r_cuadrado_test[i] <- 1 - (sse_test / sst_test)
    }

    # Overall statistics
    rmse_global <- sqrt(mean((bart_df$fitness - predicciones_cv)^2))
    r2_medio <- mean(r_cuadrado_test)

    importancia_promedio <- importancia_acumulada / k_fold
    ranking <- data.frame(
      Mutacion = names(importancia_promedio),
      Importancia_Media = importancia_promedio
    ) %>% arrange(desc(Importancia_Media))

    # Results for this combination
    return(tibble(
      RMSE = rmse_global,
      R2_Medio = r2_medio,
      Ranking_Importancia = list(ranking)
    ))
  }
  resultados_finales <- hiper_grid %>%
    mutate(
    resultados_modelo = pmap(
    list(n.trees, k),
    evaluar_cv_completa
  )
  ) %>%
    unnest(resultados_modelo) # Expand the two metrics
  if (order_ranking == "RMSE") {
    resultados_finales <- resultados_finales %>% arrange(RMSE)
  } else {
    resultados_finales <- resultados_finales %>% arrange(desc(R2_Medio))
  }

  # Results

  # Comparison table
  print("--- COMPARATIVA DE MODELOS ---")
  print(resultados_finales %>% select(-Ranking_Importancia))

  # Importance in the top-ranked model
  mejor_modelo_importancia <- resultados_finales$Ranking_Importancia[[1]]

  print("--- TOP 3 MUTACIONES DEL MEJOR MODELO ---")
  print(head(mejor_modelo_importancia, 3))
  n_best_cats <- nrow(mejor_modelo_importancia)
  # Preserve both comparisons when the notebook runs in sequence.
  destination <- output_dir("bart", order_ranking)
  csv_path <- file.path(destination, paste0(pob_name, ".csv"))
  if (n_best_cats > 5) {
    write.csv(mejor_modelo_importancia[1:5, ], file = csv_path, row.names = FALSE)
  } else {
    write.csv(mejor_modelo_importancia[1:n_best_cats, ], file = csv_path, row.names = FALSE)
  }
}
