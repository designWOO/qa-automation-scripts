# [5] Dependencies
import csv
import argparse
from pathlib import Path
import openpyxl
from openpyxl.styles import PatternFill



# [6] Argument parsing
proname = argparse.ArgumentParser(description="Convert a measurement CSV to an Excel table")
proname.add_argument("rowdatapath", help="path to the measurement CSV")
myargs = proname.parse_args()
result_xlsx = Path(myargs.rowdatapath).with_suffix(".xlsx")



# [7] Data structure init
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "measurements"
red_fill = PatternFill(fill_type="solid", start_color="FFC7CE")



# [8] Loop: read → write
with open(myargs.rowdatapath, encoding="utf-8") as l:
    for jul in csv.reader(l):
        ws.append(jul)
        if jul[4] == "FAIL":
            ws.cell(row=ws.max_row, column=5).fill = red_fill




# [9] Output
wb.save(result_xlsx)
print(f"Saved: {result_xlsx}")