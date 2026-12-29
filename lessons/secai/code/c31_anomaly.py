# Flag days where a user's downloads are far from their usual.
from statistics import mean, stdev

history_mb = [120, 95, 130, 110, 105, 125, 115, 100, 118, 122]
today_mb = 4600

mu, sd = mean(history_mb), stdev(history_mb)
z = (today_mb - mu) / sd
print(f"usual {mu:.0f} MB (sd {sd:.0f}); today {today_mb} MB; z={z:.0f}")
print("anomaly - review" if z > 3 else "normal")
