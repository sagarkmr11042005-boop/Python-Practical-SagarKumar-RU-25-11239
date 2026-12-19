# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 4
# Question Number: 4.1

import os
from datetime import datetime
from collections import Counter

script_folder = os.path.dirname(os.path.abspath(__file__))

log_file = os.path.join(script_folder, "server.log")
report_file = os.path.join(script_folder, "report.txt")
audit_file = os.path.join(script_folder, "audit.txt")

# Create sample log file
log_data = [
    "INFO Server started",
    "INFO User logged in",
    "WARNING High memory usage",
    "ERROR Database connection failed",
    "INFO Request processed",
    "INFO User logged out",
    "ERROR File not found",
    "WARNING Slow network",
    "INFO Server running",
    "ERROR Payment failed",
    "INFO New user registered",
    "WARNING CPU usage high",
    "INFO Backup completed",
    "ERROR Connection timeout",
    "INFO Request received",
    "WARNING Disk space low",
    "INFO Data saved",
    "ERROR Authentication failed",
    "INFO Server response successful",
    "INFO System running normally"
]

with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(log_data))

# Read log file
with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

# Count log levels
info_count = 0
warning_count = 0
error_count = 0
words = []

for line in lines:
    if "INFO" in line:
        info_count += 1
    elif "WARNING" in line:
        warning_count += 1
    elif "ERROR" in line:
        error_count += 1

    words.extend(line.split())

# Find common words
common_words = Counter(words).most_common(5)

# Generate report
with open(report_file, "w", encoding="utf-8") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("==========================\n")
    file.write(f"Total Entries: {len(lines)}\n")
    file.write(f"INFO: {info_count}\n")
    file.write(f"WARNING: {warning_count}\n")
    file.write(f"ERROR: {error_count}\n")
    file.write("\nTop 5 Common Words:\n")

    for word, count in common_words:
        file.write(f"{word}: {count}\n")

# Create audit file
with open(audit_file, "w", encoding="utf-8") as file:
    file.write("AUDIT LOG\n")
    file.write("Report generated at: ")
    file.write(datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    file.write("\n")

# Display results
print("\nSERVER LOG ANALYSIS")
print("===================")
print("Total Entries:", len(lines))
print("INFO:", info_count)
print("WARNING:", warning_count)
print("ERROR:", error_count)

print("\nTop 5 Common Words:")
for word, count in common_words:
    print(word, ":", count)

print("\nAll files created successfully!")

print("Server Log:", os.path.exists(log_file))
print("Report:", os.path.exists(report_file))
print("Audit:", os.path.exists(audit_file))
print("Location:", script_folder)