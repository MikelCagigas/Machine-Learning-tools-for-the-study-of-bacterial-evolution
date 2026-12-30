# Table layout for the BART notebook.
mat_cleaning <- function(df_datos) {
  data <- read.csv(df_datos, sep = "\t")
  # Table layout
  n <- nrow(data)
  fitness <- data[n,]
  fitness <- fitness[,is.na(fitness) == FALSE] # Column selection
  fit_cols <- colnames(fitness)
  data <- data[fit_cols]
  data$Mutation[n] <- "fitness"
  # Row names
  bart_df <- data
  rownames(bart_df) <- data$Mutation
  bart_df <- t(bart_df)[-1,] # The first row contains the original identifiers.
  rownames(bart_df) <- c(1:nrow(bart_df)[1]) # Sequential row labels
  bart_df <- as.data.frame(bart_df)
  m <- ncol(bart_df)
  bart_df[, 1:m] <- lapply(bart_df[,1:m], as.numeric) # Restore numeric types after transposition.

  return(bart_df)
}
