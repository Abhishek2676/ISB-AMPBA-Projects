## Install package nycflights13 and dplyr for calculations
install.packages("nycflights13")
install.packages("dplyr")
install.packages("lubridate")

## Call Libraries
library("nycflights13")
library("dplyr")
library(ggplot2)
library(lubridate)


##Clear Environment Variables
rm(list=ls())

## Load all datasets
data(flights, package = "nycflights13")
data(airlines, package = "nycflights13")
data(airports, package = "nycflights13")
data(planes, package = "nycflights13")
data(weather, package = "nycflights13")

## View all datasets
View(flights)
View(airlines)
View(airports)
View(planes)
View(weather)

## Understanding the dataset
??nycflights13   ## understanding the package
?flights      ## flights dataset
?airlines   ## airlines dataset
?airports   ## airports dataset
?planes   ## planes dataset
?weather   ## weather dataset
summary(flights)
summary(airlines)
summary(airports)
summary(planes)
summary(weather)

################# Assignment Answers ######################

## 1 airlines having most and least delays on average
## a) Compute mean and median departure delay for each airline
airline_dep_delay <- flights %>%
  group_by(carrier) %>%
  summarize(mean_dep_delay = mean(dep_delay, na.rm = TRUE), 
    median_dep_delay = median(dep_delay, na.rm = TRUE),
    count_of_obs = n()
  )

## Add Flight names to corresponding carrier
airline_dep_delay_named <- airline_dep_delay %>%
  left_join(airlines, by = "carrier") %>%
  select(name, carrier, mean_dep_delay, median_dep_delay, count_of_obs)

print("Mean and Median Departure Delays for Each Airline:")
print(airline_dep_delay_named)

## b) Rank airlines by mean departure delay (best to worst)
airline_ranking <- airline_dep_delay_named %>%
  arrange(mean_dep_delay)

print("Airline Ranking (Best to Worst) by Mean Departure Delay:")
print(airline_ranking)

################################################################

### 2. a) Compare the average departure delay for flights from JFK, LGA, and EWR
avg_dep_delay <- flights %>%
  filter(origin %in% c("JFK", "LGA", "EWR")) %>%
  group_by(origin) %>%
  summarize(
    mean_dep_delay = mean(dep_delay, na.rm = TRUE),
    count_of_flights = n()) %>%
  arrange(mean_dep_delay)
  

# Print the result
print("Average departure delay for flights from JFK, LGA, and EWR:")
print(avg_dep_delay)

#### b) Boxplot to visualize differences between airports:

## Create new column to identify Cancelled flights:
flights <- flights %>%
  mutate(cancelled = ifelse(is.na(dep_time), 1, 0))

# Filter out canceled flights
flights_filtered <- flights %>%
  filter(cancelled == 0)  # Keep only non-canceled flights

# Create Boxplot:
ggplot(flights_filtered %>% filter(origin %in% c("JFK", "LGA", "EWR")), aes(x = origin, 
 y = dep_delay, fill = origin)) +
geom_boxplot(outlier.colour = "red", outlier.shape = 16, alpha = 0.6) +
  labs(title = "Departure Delays by Airport", x = "Airport", y = "Departure Delay (minutes)") +
  theme_minimal()

################################################################

### 3. a) Calculate the average departure delay for each month:

# Merging airlines data with filtered flights data:
flights_filtered_named <- flights_filtered %>%
  left_join(airlines, by = "carrier")

# Monthly avg departure delays:
monthly_avg_dep_delays <- flights_filtered_named %>%
  mutate(month = month(time_hour, label = TRUE)) %>%
  group_by(month) %>%
  summarize(mean_dep_delay = mean(dep_delay, na.rm = TRUE))

# Print the Monthly Avg Delays:
print(monthly_avg_dep_delays)

### b) Plot delays over the months to observe trends:
# Plot average departure delay by month
ggplot(monthly_avg_dep_delays, aes(x = month, y = mean_dep_delay)) +
  geom_line(group = 1) +
  geom_point() +
  labs(title = "Average Departure Delays by Month",
       x = "Month",
       y = "Average Departure Delay (minutes)") +
  theme_minimal()

################################################################

## 4. a) Compute the Average Delay by Departure Hour
# Add an departure hour column using dep_time in mins
flights_filtered <- flights %>% 
  filter(!is.na(dep_time)) %>%  # Remove missing departure times
  mutate(dep_hour = floor(dep_time / 100))  # Extract hour from dep_time

# Group by departure hour and calculate the average delay
avg_dep_delay_by_hour <- flights_filtered %>%
  group_by(dep_hour) %>%
  summarize(
    mean_dep_delay = mean(dep_delay, na.rm = TRUE)
  )

# Print the Avg Delay by Departure Hours
print(n = 25, avg_dep_delay_by_hour)

## b) Create line plot to show change in delays throughout the day:
ggplot(avg_dep_delay_by_hour, aes(x = dep_hour, y = mean_dep_delay)) +
  geom_line(color = "blue", linewidth = 1) +  # Use `linewidth` instead of `size`
  geom_point(color = "red", size = 2) +
  labs(
    title = "Average Departure Delay by Hour",
    x = "Hour of the Day",
    y = "Average Departure Delay (minutes)"
  ) +
  theme_minimal()

################################################################

## 5. a) Calculate the correlation between flight distance and departure delay
# Calculate correlation
cor_dep_delay_distance <- cor(flights_filtered$distance, flights_filtered$dep_delay, 
                              use = "complete.obs")

# Print the correlation value
print(cor_dep_delay_distance)

## b) Scatterplot to visualize the relationship
# Create the scatterplot
ggplot(flights_filtered, aes(x = distance, y = dep_delay)) +
  geom_point(alpha = 0.3, color = "blue") +  # Add transparency for better visibility
  geom_smooth(method = "lm", color = "red", se = FALSE) +  # Add trend line
  labs(title = "Relationship Between Flight Distance and Departure Delay",
       x = "Flight Distance (miles)",
       y = "Departure Delay (minutes)") +
  theme_minimal()

################################################################

## 6. a) To compute the ratio of air time to distance for each airline.
# Calculate the efficiency ratio: air_time / distance
airline_efficiency <- flights %>%
  filter(!is.na(air_time) & !is.na(distance)) %>%  # Remove cancelled flights
  group_by(carrier) %>%
  summarize(
    avg_time_per_mile = mean(air_time / distance, na.rm = TRUE),  # Time per mile
    avg_speed = mean(distance / air_time * 60, na.rm = TRUE)  # Speed in mph
  ) %>%
  arrange(avg_time_per_mile)  # Sort by efficiency (lower is better)

airline_efficiency_named <- airline_efficiency %>%
  left_join(airlines, by = "carrier") %>%
  select(name, carrier, avg_time_per_mile, avg_speed)

# Print results
print(airline_efficiency_named)

################################################################

## 7. Airline based on best for business travellers who value punctuality
airline_punctuality <- flights %>%
  filter(!is.na(dep_delay) & !is.na(arr_delay)) %>%  # Remove cancelled flights
  group_by(carrier) %>%
  summarize(
    avg_dep_delay = mean(dep_delay, na.rm = TRUE),  # Avg departure delay
    avg_arr_delay = mean(arr_delay, na.rm = TRUE)  # Avg arrival delay
  ) %>%
  arrange(avg_dep_delay)  # Sort by efficiency (lower is better)

airline_punctuality_named <- airline_punctuality %>%
  left_join(airlines, by = "carrier") %>%
  select(name, carrier, avg_dep_delay, avg_arr_delay)

# Print results
print(airline_punctuality_named)
