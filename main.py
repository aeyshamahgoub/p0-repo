import subprocess
from datetime import datetime


def run_command(command):
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout


def main():
    report = ""

    report += "=" * 50 + "\n"
    report += "SRE Diagnostic & Automated VM Deployment Tool\n"
    report += "=" * 50 + "\n"
    report += f"Report generated at: {datetime.now()}\n\n"

    report += "=== MEMORY USAGE ===\n"
    report += run_command(["free", "-h"]) + "\n"

    report += "=== DISK USAGE ===\n"
    report += run_command(["df", "-h"]) + "\n"

    report += "=== TOP PROCESSES (FIRST 10 LINES) ===\n"
    process_output = run_command(["ps", "aux"])
    process_lines = process_output.splitlines()[:10]
    report += "\n".join(process_lines) + "\n\n"

    report += "=== NETWORK CONNECTIONS ===\n"
    report += run_command(["ss", "-tuln"]) + "\n"

    print(report)

    with open("reports/system_report.txt", "w") as file:
     file.write(report)

    print("Report saved to reports/system_report.txt")


if __name__ == "__main__":
    main()
