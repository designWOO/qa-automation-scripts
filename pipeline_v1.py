# [1] Goal: raw 로그를 읽어 CSV로 정리하고, 그 CSV를 엑셀로 변환해 FAIL을 빨간색으로 표시한다
# [2] Input: sample_test_log.txt (텍스트 로그 / 한 줄 = 테스트 1회 실행 기록)
# [3] Output:
#       sample_test_log.csv (columns: time · test_id · test_name · result · error_code)
#       sample_test_log.xlsx (FAIL인 result 칸 빨간색)
# [4] Logic:
#     Formula: 없음 (뽑아서 옮기기만)
#     Each line: 5개 항목을 re.search로 뽑기 → CSV 한 줄에 쓰기
#     Edge cases: PASS 줄은 에러코드가 없음 → re.search가 None → try/except로 빈칸 처리
#                 빈 줄이나 모양이 다른 줄 → 건너뛰고 warning 기록
#     Then: CSV를 다시 읽어 엑셀로 옮기고 FAIL 칸 색칠 (#5 방식)
# [5] Dependencies: re, csv, argparse, pathlib, openpyxl (PatternFill), logging

import re
import csv
import argparse
import logging
from pathlib import Path
import openpyxl
from openpyxl.styles import PatternFill
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# [6] Argument parsing
parser = argparse.ArgumentParser(description="Log -> CSV -> Excel pipeline")
parser.add_argument("logpath", help="path to the raw test log")
argpare = parser.parse_args()
logpath = Path(argpare.logpath)
csvpath = logpath.with_suffix(".csv")
xlsxpath = logpath.with_suffix(".xlsx")

# [7] Data structure init
final = []
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Results"
red_fill = PatternFill(fill_type="solid", start_color="FFC7CE")

# [8-1] Loop: log -> rows
logging.info(f"Start: {logpath}")                                          # 1
try:
    with open(logpath, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            m = re.search(r"(\d{2}:\d{2}:\d{2}) (TC\d+) (\w+) (PASS|FAIL)", line)
            if m is None:
                if line:
                    logging.warning(f"Skipped line: {line}")
                continue
            time, test_id, test_name, result = m.groups()
            try:
                error_code = re.search(r"E\d{3}", line).group()            # 2
            except AttributeError:
                error_code = ""
            final.append([time, test_id, test_name, result, error_code])
except FileNotFoundError:
    logging.error(f"Log file not found: {logpath}")
    raise SystemExit(1)

# [9-1] Output: write CSV
with open(csvpath, "w", newline="", encoding="utf-8") as e:
    writer = csv.writer(e)
    writer.writerow(["time", "test_id", "test_name", "result", "error_code"])
    writer.writerows(final)
logging.info(f"CSV saved: {csvpath} ({len(final)} rows)")                   # 4

# [8-2] Loop: CSV -> Excel  (3: CSV 저장 아래로 이동)
with open(csvpath, encoding="utf-8") as f:
    for row in csv.reader(f):
        ws.append(row)
        if row[3] == "FAIL":
            ws.cell(row=ws.max_row, column=4).fill = red_fill

# [9-2] Output: save Excel
try:
    wb.save(xlsxpath)                                                       # 5
    logging.info(f"Excel saved: {xlsxpath}")
except PermissionError:
    logging.error(f"Close {xlsxpath} in Excel and run again")