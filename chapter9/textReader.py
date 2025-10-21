import os
import re, time

# Choose the log directory (user logs first, safer than /var/log)
log_dir = os.path.expanduser("~/Library/Logs")

# Regex for common date formats (YYYY-MM-DD, DD/MM/YYYY, Mon DD, YYYY)
date_pattern = re.compile(
    r"\b(?:\d{4}-\d{2}-\d{2}"       # 2025-08-24
    r"|\d{2}/\d{2}/\d{4}"           # 24/08/2025
    r"|\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}"  # Aug 24 16:20:01
    r")\b"
)

# Go through all log files
for root, _, files in os.walk(log_dir):
    for file in files:
        if file.endswith(".log") or file.endswith('.txt'):  # only look at .log files
            filepath = os.path.join(root, file)
            try:
                with open(filepath, "r", errors="ignore") as f:
                    for line in f:
                        matches = date_pattern.findall(line)
                        if matches:
                            print(f"[{file}] {matches}")
                            time.sleep(0)
            except PermissionError:
                print(f"Skipping {filepath} (no permission)")
