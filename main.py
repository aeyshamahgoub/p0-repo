import subprocess
from datetime import datetime


RESOURCE_GROUP = "p0-sre-rg"
LOCATION = "SwedenCentral"
VM_NAME = "p0-sre-vm"
ADMIN_USER = "azureuser"
VM_SIZE = "Standard_B2ats_v2"


def run_command(command):
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout


def analyze_log_file(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0

    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

    return error_count, warning_count, info_count


def deploy_vm():
    print("\nDeploying Azure VM...\n")

    subprocess.run([
        "az", "group", "create",
        "--name", RESOURCE_GROUP,
        "--location", LOCATION
    ])

    subprocess.run([
        "az", "vm", "create",
        "--resource-group", RESOURCE_GROUP,
        "--location", LOCATION,
        "--name", VM_NAME,
        "--image", "Ubuntu2204",
        "--size", VM_SIZE,
        "--admin-username", ADMIN_USER,
        "--generate-ssh-keys",
        "--storage-sku", "Standard_LRS"
    ])

    subprocess.run([
        "az", "vm", "auto-shutdown",
        "--resource-group", RESOURCE_GROUP,
        "--name", VM_NAME,
        "--time", "1800"
    ])

    print("\nAzure VM deployment complete!\n")


def delete_resources():
    print("\nDeleting Azure resources...\n")

    subprocess.run([
        "az", "group", "delete",
        "--name", RESOURCE_GROUP,
        "--yes",
        "--no-wait"
    ])

    print("\nResource group deletion started.\n")


def main():
    print("1. Run Diagnostics")
    print("2. Deploy Azure VM")
    print("3. Delete Azure Resources")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "2":
        deploy_vm()
        return

    if choice == "3":
        delete_resources()
        return

    if choice == "4":
        return

    report = ""
    report += "=" * 50 + "\n"
    report += "SRE Diagnostic Report\n"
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

    errors, warnings, infos = analyze_log_file("logs/sample.log")

    report += "=== LOG ANALYSIS ===\n"
    report += f"Errors found: {errors}\n"
    report += f"Warnings found: {warnings}\n"
    report += f"Info messages found: {infos}\n\n"

    print(report)

    with open("reports/system_report.txt", "w") as file:
        file.write(report)

    print("Report saved to reports/system_report.txt")


if __name__ == "__main__":
    main()