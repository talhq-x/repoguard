import sys

tool_name = "SecGate"
version = "0.3.0"


def scan_file(target_file):
    line_number = 0
    findings = 0

    try:
        with open(target_file, "r", encoding="utf-8") as file:
            for line in file:
                line_number = line_number + 1

                if "sk-" in line:
                    print(f"[HIGH] Line {line_number}: OpenAI API key leak detected!")
                    findings = findings + 1
                if "AKIA" in line:
                    print(f"[HIGH] Line {line_number}: AWS Access Key leak detected!")
                    findings = findings + 1
                if "ghp_" in line:
                    print(f"[HIGH] Line {line_number}: GitHub Token leak detected!")
                    findings = findings + 1
                if "DEBUG = True" in line:
                    print(f"[MEDIUM] Line {line_number}: Debug mode is enabled!")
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

print(f"[{tool_name} v{version}] Scanning {target_file}...")
total_findings = scan_file(target_file)
print(f"Scan complete. Total findings: {total_findings}")