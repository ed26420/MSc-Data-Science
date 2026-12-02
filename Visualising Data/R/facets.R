library(tidyverse)
library(ggthemes)
library(vroom)

c1 <- vroom("datasets/CarnegieMU/7890488/USW00014839.csv") # Milwaukee
c2 <- vroom("datasets/CarnegieMU/7890488/USW00023044.csv") # El Paso
c3 <- vroom("datasets/CarnegieMU/7890488/USW00094728.csv") # New York
c4 <- vroom("datasets/CarnegieMU/7890488/USW00023183.csv") # Phoenix
c5 <- vroom("datasets/CarnegieMU/7890488/USW00013874.csv") # Atlanta
c6 <- vroom("datasets/CarnegieMU/7890488/USW00094012.csv") # Havre, Montana

c1$city <- "Milwaukee"; c2$city <- "El Paso"; c3$city <- "New York"
c4$city <- "Phoenix";   c5$city <- "Atlanta"; c6$city <- "Havre (MT)"

cities <- bind_rows(c1, c2, c3, c4, c5, c6)

citiesL <- pivot_longer(
  data = cities,
  cols = tmax:tmin,
  names_to = "tminmax",
  values_to = "temp"
)

filter(citiesL, lubridate::year(Date) >= 2010, tminmax == "tmin") |>
  ggplot(aes(x = Date, y = temp)) +
  geom_point(aes(color = city), size = 0.01, show.legend = FALSE) +
  facet_wrap(vars(city), ncol = 3) +
  scale_color_wsj() +
  scale_x_date(date_breaks = "2 years", date_labels = "%Y") +
  scale_y_continuous(breaks = c(-40, -20, 0, 20, 40, 60, 80, 100)) +
  labs(
    x = "",
    y = "Temperature (F)",
    color = "City",
    subtitle = "Minimum Temperatures 2010-2022"
  ) +
  theme_light()