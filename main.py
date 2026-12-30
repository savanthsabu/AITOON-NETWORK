import json
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
CONFIG_FILE = ROOT / "config.json"


def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError("config.json is missing!")

    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def setup_workspace():
    folders = [
        "ideas",
        "scripts",
        "assets",
        "voiceovers",
        "videos",
        "published",
        "reports"
    ]

    for folder in folders:
        (ROOT / folder).mkdir(exist_ok=True)

    print("[OK] Production workspace ready.")


def create_daily_report(config):
    today = datetime.now().strftime("%Y-%m-%d")

    report = {
        "project": config["project"],
        "date": today,
        "daily_target": config["daily_target"],
        "completed": 0,
        "status": "Awaiting production",
        "tasks": [
            "Research story ideas",
            "Write scripts",
            "Generate visual assets",
            "Create voiceovers",
            "Assemble videos",
            "Review video quality",
            "Prepare publishing"
        ]
    }

    report_path = ROOT / "reports" / f"{today}.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"[OK] Daily report created: {report_path}")


def main():
    print("==============================")
    print("       AITOON NETWORK")
    print("    PRODUCTION CONTROLLER")
    print("==============================")

    config = load_config()

    setup_workspace()
    create_daily_report(config)

    print("\nSystem initialized successfully.")
    print("Production automation is not yet connected.")


if __name__ == "__main__":
    main()
