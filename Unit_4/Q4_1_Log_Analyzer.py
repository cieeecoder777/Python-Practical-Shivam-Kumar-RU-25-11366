# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
import re

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed successfully",
    "2026-12-01 09:25:00 INFO User logout completed",
    "2026-12-01 09:30:00 WARNING CPU usage is high",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup started",
    "2026-12-01 09:45:00 INFO Backup completed",
    "2026-12-01 09:50:00 WARNING Disk space low",
    "2026-12-01 09:55:00 INFO Server check passed",
    "2026-12-01 10:00:00 ERROR Network timeout",
    "2026-12-01 10:05:00 INFO User login completed",
    "2026-12-01 10:10:00 INFO Request processed successfully",
    "2026-12-01 10:15:00 WARNING High memory usage detected",
    "2026-12-01 10:20:00 INFO Server running normally",
    "2026-12-01 10:25:00 ERROR Database connection failed",
    "2026-12-01 10:30:00 INFO Backup completed",
    "2026-12-01 10:35:00 INFO Server stopped safely"
]

with open("server.log", "w") as f:
    f.write("\n".join(log_lines) + "\n")

with open("server.log", "r") as f:
    lines = f.readlines()

counts = Counter()
words = []
for line in lines:
    for level in ("INFO", "WARNING", "ERROR"):
        if level in line:
            counts[level] += 1
    words.extend(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG ANALYSIS",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    f"INFO: {counts['INFO']}",
    f"WARNING: {counts['WARNING']}",
    f"ERROR: {counts['ERROR']}",
    "Top 5 words: " + str(Counter(words).most_common(5))
]
with open("report.txt", "w") as f:
    f.write("\n".join(report))

with open("audit.txt", "a") as f:
    f.write("Executed at " + datetime.now().isoformat(timespec="seconds") + "\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
