import sys

TOOL_NAME = "SecGate"
VERSION = "0.4.0"

RULES = [
    {
        "pattern": "sk-",
        "severity": "HIGH",
        "message": "OpenAI API key leak detected!",
    },
    {
        "pattern": "AKIA",
        "severity": "HIGH",
        "message": "AWS Access Key leak detected!",
    },
    {
        "pattern": "ghp_",
        "severity": "HIGH",
        "message": "GitHub Token leak detected!",
    },
    {
        "pattern": "AIza",
        "severity": "HIGH",
        "message": "Google / Gemini API key leak detected!",
    },
    {
        "pattern": "DEBUG = True",
        "severity": "MEDIUM",
        "message": "Debug mode is enabled!",
    },
    {
        "pattern": "verify=False",
        "severity": "MEDIUM",
        "message": "SSL certificate verification disabled!",
    },
]


def scan_file(target_file):
    line_number = 0
    findings = 0

    try:
        with open(target_file, "r", encoding="utf-8") as file:
            for line in file:
                line_number = line_number + 1

                for rule in RULES:
                    if rule["pattern"] in line:
                        print(f"[{rule['severity']}] Line {line_number}: {rule['message']}")
                        findings = findings + 1
    except FileNotFoundError:
        print(f"[ERROR] File not found: {target_file}")
        sys.exit(1)
    except PermissionError:
        print(f"[ERROR] Cannot open '{target_file}'. Make sure it is a readable file, not a folder.")
        sys.exit(1)

    return findings


if len(sys.argv) < 2:
    print("Usage: python scanner.py <file_path>")
    sys.exit(1)

target_file = sys.argv[1]

print(f"[{TOOL_NAME} v{VERSION}] Scanning {target_file}...")
total_findings = scan_file(target_file)
print(f"Scan complete. Total findings: {total_findings}")