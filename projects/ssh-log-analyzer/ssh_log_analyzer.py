import re
import sys
from collections import Counter

SAMPLE_LOGS = """Dec 10 06:12:01 server sshd[1021]: Failed password for invalid user admin from 192.168.1.45 port 51234 ssh2
Dec 10 06:12:05 server sshd[1021]: Failed password for invalid user admin from 192.168.1.45 port 51236 ssh2
Dec 10 06:12:09 server sshd[1021]: Failed password for root from 192.168.1.45 port 51238 ssh2
Dec 10 06:14:22 server sshd[1045]: Accepted password for lucia from 10.0.0.12 port 54321 ssh2
Dec 10 06:18:40 server sshd[1088]: Failed password for ubuntu from 203.0.113.88 port 44120 ssh2
Dec 10 06:21:11 server sshd[1102]: Accepted publickey for deploy from 10.0.0.15 port 60112 ssh2"""


def analyze_logs(log_lines, brute_force_threshold=3):
    failed_ips = Counter()
    successful_logins = []
    failed_events = []

    # Regex patterns for standard Linux auth.log SSH entries
    failed_pattern = re.compile(
        r"^(\w+\s+\d+\s+\d+:\d+:\d+).*Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)"
    )
    accepted_pattern = re.compile(
        r"^(\w+\s+\d+\s+\d+:\d+:\d+).*Accepted (?:password|publickey) for (\S+) from (\d+\.\d+\.\d+\.\d+)"
    )

    for line in log_lines:
        line = line.strip()
        failed_match = failed_pattern.search(line)
        if failed_match:
            timestamp, user, ip = failed_match.groups()
            failed_ips[ip] += 1
            failed_events.append((timestamp, user, ip))
            continue

        accepted_match = accepted_pattern.search(line)
        if accepted_match:
            timestamp, user, ip = accepted_match.groups()
            successful_logins.append((timestamp, user, ip))

    print("=" * 52)
    print("SSH AUTHENTICATION LOG ANALYSIS REPORT")
    print("=" * 52)
    print(f"Total Successful Logins : {len(successful_logins)}")
    print(f"Total Failed Attempts   : {len(failed_events)}\n")

    print("--- Successful Logins ---")
    for ts, user, ip in successful_logins:
        print(f"[{ts}] User: {user:<12} | IP: {ip}")

    print("\n--- Failed Login Attempts by IP ---")
    for ip, count in failed_ips.most_common():
        alert = " [ALERT: Potential Brute-Force]" if count >= brute_force_threshold else ""
        print(f"IP: {ip:<16} | Failed Attempts: {count}{alert}")
    print("=" * 52)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        log_file = sys.argv[1]
        try:
            with open(log_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
            print(f"Analyzing file: {log_file}\n")
        except FileNotFoundError:
            print(f"Error: File '{log_file}' not found.")
            sys.exit(1)
    else:
        print("No log file provided. Running on built-in sample auth.log data...\n")
        lines = SAMPLE_LOGS.splitlines()

    analyze_logs(lines)
