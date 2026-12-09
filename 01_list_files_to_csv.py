import csv
from pathlib import Path
from datetime import datetime

folder = Path(".")  # ① 볼 폴더 ("." = 지금 폴더)

with open("file_list.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "size_bytes", "modified"])   # ② 머리줄

    for p in folder.iterdir():          # ③ 파일을 하나씩 꺼내기
        if p.is_file():
            info = p.stat()
            modified = datetime.fromtimestamp(info.st_mtime).strftime("%Y-%m-%d %H:%M")
            writer.writerow([p.name, info.st_size, modified])