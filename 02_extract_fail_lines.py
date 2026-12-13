from pathlib import Path

log_path = Path("sample_test_log.txt")
fail_lines = []

with open(log_path, encoding = "utf8") as f:
    for line in f:
        line = line.strip()
        if "FAIL" in line:
            fail_lines.append(line)


print(f"총 FAIL: {len(fail_lines)}개")

for line in fail_lines:
    print(" -", line)

with open("fail_summary.txt", "w", encoding="utf8") as f:
    for line in fail_lines:
        f.write(line + "\n")
