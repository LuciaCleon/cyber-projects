import re
import sys

COMMON_WEAK_PATTERNS = {
    "password",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "welcome",
    "letmein",
    "iloveyou",
    "passw0rd",
    "changeme",
}


def audit_password(password: str) -> tuple[bool, list[str]]:
    issues = []

    # 1. Length threshold (12+ characters for modern enterprise compliance)
    if len(password) < 12:
        issues.append(f"Length is {len(password)} characters (minimum 12 required).")

    # 2. Character complexity checks
    if not re.search(r"[A-Z]", password):
        issues.append("Missing at least one uppercase letter (A-Z).")
    if not re.search(r"[a-z]", password):
        issues.append("Missing at least one lowercase letter (a-z).")
    if not re.search(r"\d", password):
        issues.append("Missing at least one number (0-9).")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\\[\]~`]", password):
        issues.append("Missing at least one special character (e.g., !, @, #, $).")

    # 3. Common weak passwords & predictable sequences
    lower_pw = password.lower()
    if any(weak in lower_pw for weak in COMMON_WEAK_PATTERNS):
        issues.append("Contains a commonly breached word or default password pattern.")
    if re.search(r"(.)\1{2,}", password):
        issues.append("Contains 3 or more repeated characters in a row (e.g., 'aaa' or '111').")
    if re.search(r"(0123|1234|2345|3456|4567|5678|6789|abcd|qwerty)", lower_pw):
        issues.append("Contains a predictable keyboard or numeric sequence.")

    is_compliant = len(issues) == 0
    return is_compliant, issues


def print_report(password: str) -> None:
    is_compliant, issues = audit_password(password)
    masked = "*" * len(password)

    print("\n" + "=" * 54)
    print("PASSWORD COMPLIANCE AUDIT REPORT")
    print("=" * 54)
    print(f"Input Checked : {masked} ({len(password)} chars)")

    if is_compliant:
        print("Status        : COMPLIANT (Meets all security standards)")
        print("Feedback      : Strong password! No policy violations found.")
    else:
        print(f"Status        : NON-COMPLIANT ({len(issues)} issue(s) found)")
        print("\nHow to fix:")
        for idx, issue in enumerate(issues, 1):
            print(f"  {idx}. {issue}")
    print("=" * 54)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        candidate = sys.argv[1]
    else:
        candidate = input("Enter a password to audit: ").strip()

    if not candidate:
        print("Error: No password provided.")
        sys.exit(1)

    print_report(candidate)

