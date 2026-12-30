# Input table ----
matrix_prep <- function(path, file) {

    # Table layout for the network analysis

    data <- read.csv(file.path(path, file), sep = "\t")
    # Row labels before transposition
    rownames(data) <- data$Mutation
    n <- dim(data)[1]
    # Final row label
    rownames(data)[n] <- "fitness"

    data <- data[,-1]
    
    t_data <- as.data.frame(t(data))
    t_data[,1:(n-1)] <- lapply(t_data[,1:(n-1)], as.factor)
    # The network comparison excludes the fitness column.
    rows <- dim(t_data)[1]
    cols <- dim(t_data)[2]
    t_data <- t_data[, -cols]
    return (t_data)
}
