# analysis.R
library(ggplot2)
library(dplyr)

data <- tibble(x = 1:10, y = (1:10)^2)
p <- ggplot(data, aes(x, y)) + geom_line()
print("R analysis script completed")
