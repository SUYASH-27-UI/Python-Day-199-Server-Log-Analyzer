
import re
import csv
from collections import Counter

LOG_PATTERN = re.compile(
    r'^(\S+) \S+ \S+ \[[^\]]+\] "([^"]*)" (\d{3}) (\S+)'
)


def analyze_logs(filename):
    status_counts = Counter()
    ip_counts = Counter()
    errors = []

    total_requests = 0
    invalid_lines = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            match = LOG_PATTERN.match(line)

            if not match:
                invalid_lines += 1
                continue

            ip, request, status, size = match.groups()
            status = int(status)

            total_requests += 1
            status_counts[status] += 1
            ip_counts[ip] += 1

            if status >= 400:
                errors.append([line_number, ip, status, request])

    return total_requests, invalid_lines, status_counts, ip_counts, errors


def save_report(status_counts, ip_counts, errors):
    with open("error_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Line", "IP Address", "Status", "Request"])
        writer.writerows(errors)

    with open("summary_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Value", "Count"])

        for status, count in sorted(status_counts.items()):
            writer.writerow(["Status", status, count])

        for ip, count in ip_counts.most_common():
            writer.writerow(["IP Address", ip, count])


def main():
    filename = input("Enter log file name: ").strip()

    try:
        total, invalid, statuses, ips, errors = analyze_logs(filename)

        print("\n===== SERVER LOG REPORT =====")
        print("Total Requests:", total)
        print("Invalid Lines:", invalid)

        print("\nStatus Code Summary:")
        for status, count in sorted(statuses.items()):
            print(f"{status}: {count}")

        print("\nTop IP Addresses:")
        for ip, count in ips.most_common(5):
            print(f"{ip}: {count} requests")

        print("\nError Requests:", len(errors))

        save_report(statuses, ips, errors)
        print("\nReports saved successfully!")

    except FileNotFoundError:
        print("Log file not found!")

    except PermissionError:
        print("Permission denied!")

    except OSError as error:
        print("File error:", error)


if __name__ == "__main__":
    main()
