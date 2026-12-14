import re
import argparse
from pathlib import Path

log_path = Path("sample_test_log.txt")

print("시간        테스트명        에러코드")

with open(log_path, encoding="utf8") as f:
    for line in f:
        line = line.strip()

        if "FAIL" in line:
            time = re.search(r"\d{2}:\d{2}:\d{2}", line).group()
            test_name = re.search(r"TC\d+ (\w+)", line).group(1)
            error_code = re.search(r"E\d{3}", line).group()

            print(f"{time}   {test_name:<14}  {error_code}")