import pandas as pd
import numpy as np

# Q1. Write a Pandas program to get the day of month, day of year, week number and day of week from a given series of date strings.
dates = pd.Series(['2024-01-01', '2024-02-15', '2024-03-10'])
d = pd.to_datetime(dates)

print("Q1. Day of Month:\n", d.dt.day)
print("Day of Year:\n", d.dt.dayofyear)
print("Week Number:\n", d.dt.isocalendar().week)
print("Day of Week:\n", d.dt.dayofweek)

# Q2. Write a Pandas program convert the first and last character of each word to uppercase in each word of a given series.
s = pd.Series(['hello world', 'data mining', 'python programming'])

def change(x):
    return ' '.join(w[0].upper() + w[1:-1] + w[-1].upper() if len(w) > 1 else w.upper() for w in x.split())

print("\nQ2. Result:\n", s.apply(change))

# Q3. Write a Pandas program to compute the minimum, 25th percentile, median, 75th, and maximum of a given series
s = pd.Series([10, 20, 30, 40, 50])

print("\nQ3. Minimum:", s.min())
print("25th Percentile:", s.quantile(0.25))
print("Median:", s.median())
print("75th Percentile:", s.quantile(0.75))
print("Maximum:", s.max())

# Q4. Write a Pandas program to create the mean and standard deviation of the data of a given Series. Sample data:(data = [1,2,3,4,5,6,7,8,9,5,3])
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 5, 3]
s = pd.Series(data)

print("\nQ4. Mean:", s.mean())
print("Standard Deviation:", s.std())

# Q5. Write a Pandas program to compute the Euclidean distance between two given series Euclidean distance.
s1 = pd.Series([1, 2, 3])
s2 = pd.Series([4, 5, 6])

print("\nQ5. Euclidean Distance:", np.linalg.norm(s1 - s2))

# Q6. Write a Pandas program to create a TimeSeries to display all the Sundays of given year.
year = 2026
sundays = pd.date_range(start=str(year)+'-01-01',
                        end=str(year)+'-12-31',
                        freq='W-SUN')

print("\nQ6. All Sundays:\n", sundays)
