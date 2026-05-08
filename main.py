from parser.parser import parse_logs

from analysis.analyzer import *

df = parse_logs("data/10.1.0.60 - Recent switch logs.txt")

print("\n===== EVENT COUNTS =====\n")

print(count_events(df))

print("\n===== ANOMALIES =====\n")

anomalies = detect_anomalies(df)

for anomaly in anomalies:

    print(anomaly)

df.to_csv("reports/output.csv", index=False)

print("\nReport Saved")