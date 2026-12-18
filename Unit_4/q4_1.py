# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 4
# Question: 4.1
# Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

# Files are always created in the same folder as this script
BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

log_lines = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:00:05 INFO User login successful for user admin",
    "2026-12-18 09:01:12 WARNING High memory usage detected on server",
    "2026-12-18 09:02:30 INFO Database connection established",
    "2026-12-18 09:03:45 ERROR Failed to load configuration file",
    "2026-12-18 09:04:10 INFO User login successful for user rahul",
    "2026-12-18 09:05:22 WARNING Slow response from database server",
    "2026-12-18 09:06:00 ERROR Database connection timeout",
    "2026-12-18 09:07:15 INFO File uploaded successfully by user rahul",
    "2026-12-18 09:08:40 INFO Cache cleared successfully",
    "2026-12-18 09:09:55 WARNING Disk space running low on server",
    "2026-12-18 09:10:30 ERROR Unable to send email notification",
    "2026-12-18 09:11:05 INFO User logout successful for user admin",
    "2026-12-18 09:12:18 INFO Backup started on server",
    "2026-12-18 09:13:47 WARNING Backup taking longer than expected",
    "2026-12-18 09:14:59 INFO Backup completed successfully",
    "2026-12-18 09:15:20 ERROR Invalid request received from client",
    "2026-12-18 09:16:33 INFO User login successful for user amit",
    "2026-12-18 09:17:41 WARNING Multiple failed login attempts detected",
    "2026-12-18 09:18:50 INFO Server health check passed",
    "2026-12-18 09:19:26 ERROR Service crashed unexpectedly",
    "2026-12-18 09:20:03 INFO Service restarted successfully",
    "2026-12-18 09:21:11 INFO User logout successful for user rahul",
    "2026-12-18 09:22:30 INFO Server shutdown initiated",
]

# 1. Write the sample log (write mode)
with open(LOG_FILE, "w") as f:
    for line in log_lines:
        f.write(line + "\n")
print("server.log created with", len(log_lines), "lines.")

# 2. Read and analyse (read mode)
total_lines = 0
total_words = 0
total_chars = 0
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()

with open(LOG_FILE, "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        total_words += len(line.split())
        parts = line.split()
        if len(parts) > 2 and parts[2] in levels:
            levels[parts[2]] += 1
        word_counter.update(re.findall(r"[a-z]+", line.lower()))

top5 = word_counter.most_common(5)

# 3. Write report (write mode)
with open(REPORT_FILE, "w") as f:
    f.write("========== SERVER LOG REPORT ==========\n")
    f.write(f"Total lines      : {total_lines}\n")
    f.write(f"Total words      : {total_words}\n")
    f.write(f"Total characters : {total_chars}\n\n")
    f.write("Severity counts:\n")
    for level, count in levels.items():
        f.write(f"  {level:<8}: {count}\n")
    f.write("\nTop 5 most frequent words:\n")
    for i, (word, count) in enumerate(top5, 1):
        f.write(f"  {i}. {word:<12} {count}\n")
    f.write("=======================================\n")

# 4. Append audit log (append mode)
with open(AUDIT_FILE, "a") as f:
    f.write(f"Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# Show the report on screen
with open(REPORT_FILE, "r") as f:
    print(f.read())
print("Files created: server.log, report.txt, audit.txt")