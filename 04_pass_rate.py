import csv
import argparse

parsername = argparse.ArgumentParser(description="Calculate pass rate per test from a results CSV")
parsername.add_argument("csv_result", help="path to the test results CSV")
totalparser = parsername.parse_args()

total = {}
passed = {}

with open(totalparser.csv_result, encoding="utf-8") as e:
    for row in csv.DictReader(e):
        name = row["test"]
        total[name] = total.get(name,0) + 1
        if row["result"] == "PASS":
            passed[name] = passed.get(name, 0) + 1
print("테스트명           PASS/전체   PASS율")

for name in total:
    p = passed.get(name, 0)
    rate = p/total[name]*100
    print(f"{name:<18} {p}/{total[name]:<9} {rate:.1f}%")
