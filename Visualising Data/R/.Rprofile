source("renv/activate.R")
chrome_paths <- c(
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
)
chrome_exe <- chrome_paths[file.exists(chrome_paths)][1]
if (!is.na(chrome_exe)) options(browser = chrome_exe)

.plot_file <- NULL

options(device = function(...) {
  .GlobalEnv$.plot_file <- tempfile(fileext = ".svg")
  grDevices::svg(.GlobalEnv$.plot_file, width = 8, height = 5)
})

invisible(addTaskCallback(function(expr, value, ok, visible) {
  if (!is.null(.GlobalEnv$.plot_file) && grDevices::dev.cur() > 1) {
    grDevices::dev.off()
    utils::browseURL(.GlobalEnv$.plot_file)
    .GlobalEnv$.plot_file <- NULL
  }
  TRUE
}))