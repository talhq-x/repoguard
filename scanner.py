tool_name = "RepoGuard"
version = "0.1.0"
target_file = "samples/vulnerable_app.py"

print(f"[{tool_name} v{version}] Scanning {target_file}...")

with open(target_file, "r", encoding="utf-8") as file:
    for line in file:
        if "sk-" in line:
            print("[HIGH] OpenAI API key leak detected!")
        if "AKIA" in line:
            print("[HIGH] AWS Access Key leak detected!")
        if "ghp_" in line:
            print("[HIGH] GitHub Token leak detected!")
        if "DEBUG = True" in line:
            print("[MEDIUM] Debug mode is enabled!")