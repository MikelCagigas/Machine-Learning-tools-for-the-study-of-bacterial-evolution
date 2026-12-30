# Each notebook sets project_root before sourcing this file.
output_dir <- function(...) {
    root <- Sys.getenv("LTEE_OUTPUT_DIR", unset = "")
    if (!nzchar(root)) root <- "outputs"
    root <- path.expand(root)
    if (!grepl("^(/|[A-Za-z]:/|//)", chartr("\\", "/", root))) {
        root <- file.path(project_root, root)
    }
    directory <- file.path(root, ...)
    if (!dir.exists(directory)) {
        dir.create(directory, recursive = TRUE, showWarnings = FALSE)
    }
    if (!dir.exists(directory)) stop("Cannot create output directory ", directory)
    directory
}
