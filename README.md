# IT Support & Security Automation Tools

Command-line Python utilities built to automate log auditing and user password policy checks.

## Projects

### 1. SSH Authentication Log Analyzer (`projects/ssh-log-analyzer`)
Parses Linux SSH authentication logs (`auth.log`) using regular expressions to separate successful logins from failed password attempts, tally failures by IP address, and flag potential brute-force activity.

```bash
python3 projects/ssh-log-analyzer/ssh_log_analyzer.py
