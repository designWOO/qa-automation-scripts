# QA Automation Scripts

Python scripts that turn raw device test logs into clear, reviewable results — automatically.

## 🎯 Goal

Reading long test logs by hand to find failures is slow and easy to get wrong.
This project automates the whole path, one step at a time:

```mermaid
flowchart LR
    S1["① Find<br/>files in a folder"]:::done --> S2["② Filter<br/>FAIL lines only"]:::done
    S2 --> S3["③ Break down<br/>time · test · error"]:::done
    S3 --> S4["④ Report<br/>pass rate · Excel"]:::next
    S4 --> S5["⑤ Collect<br/>from phone via ADB"]:::next
    classDef done fill:#d1f5d3,stroke:#2e7d32, color:#1b1b1b
    classDef next fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4, color:#1b1b1b
```

🟩 done  ⬜ coming next
**End goal:** raw log → failures summarized → Excel report, with one command.

## 📥 Input formats

Raw test data comes in many formats. Each one is first converted into rows and columns (CSV), then goes through the same filter → report steps.

```mermaid
flowchart LR
    TXT["📄 .txt log"]:::done --> ROWS
    CSV["📋 .csv"]:::next --> ROWS
    XLSX["📊 .xlsx Excel"]:::next --> ROWS
    PDF["📕 .pdf report"]:::later --> ROWS
    PPT["📙 .pptx report"]:::later --> ROWS
    ROWS["rows & columns<br/>(CSV)"] --> OUT["filter · count · Excel report"]
    classDef done fill:#d1f5d3,stroke:#2e7d32,color:#1b1b1b
    classDef next fill:#fff4cc,stroke:#c9a400,color:#1b1b1b
    classDef later fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4,color:#1b1b1b
```

| Format | Status |
|---|---|
| `.txt` log | 🟩 supported now |
| `.csv`, `.xlsx` | 🟨 next |
| `.pdf`, `.pptx` reports | ⬜ later |

## 🔀 How the files connect

```mermaid
flowchart LR
    LOG[("📄 sample_test_log.txt<br/>raw test log")]
    DIR[("📁 project folder")]

    LOG --> S02["02_extract_fail_lines.py<br/>keep FAIL lines"] --> O02["📄 fail_summary.txt"]
    LOG --> S03["03_parse_log_regex.py<br/>split each FAIL line"] --> O03["🖥 table on screen<br/>time | test | error"]
    DIR --> S01["01_list_files_to_csv.py<br/>list all files"] --> O01["📊 file_list.csv"]
```

| Script | Input | Output |
|---|---|---|
| `01_list_files_to_csv.py` | project folder | `file_list.csv` — name, size, last modified |
| `02_extract_fail_lines.py` | `sample_test_log.txt` | `fail_summary.txt` — FAIL lines only |
| `03_parse_log_regex.py` | any log file you name | table on screen — time, test name, error code |

## 📁 Project structure

```
qa-automation-scripts/
├── 01_list_files_to_csv.py     # script
├── 02_extract_fail_lines.py    # script
├── 03_parse_log_regex.py       # script
├── sample_test_log.txt         # input: fake raw test log (no company data)
├── README.md
└── .gitignore
   (created when you run, not uploaded)
   ├── file_list.csv
   └── fail_summary.txt
```

## ▶️ When to run what

| When… | Run | Command | What changes |
|---|---|---|---|
| A new test log arrives and you want the failures | **02** | `python 02_extract_fail_lines.py` | `fail_summary.txt` is rewritten |
| You need failure details (which test, which error) | **03** | `python 03_parse_log_regex.py <log file>` | nothing saved — shown on screen |
| You want to check which files/logs are in the folder | **01** | `python 01_list_files_to_csv.py` | `file_list.csv` is rewritten |

> ⚠️ Output files are **snapshots**. They do not update on their own — run the script again to refresh.
> 02 currently reads `sample_test_log.txt` by name. To check a different log, save it under that name (03 accepts any file name).

### Typical routine after a test run

```mermaid
flowchart LR
    A["1. Put the new log<br/>in the folder"] --> B["2. Run 01<br/>confirm it's there"]
    B --> C["3. Run 02<br/>how many FAILs?"]
    C --> D["4. Run 03<br/>which test · which error"]
```

## 🛠 Tech
Python 3 · Git / GitHub · VS Code