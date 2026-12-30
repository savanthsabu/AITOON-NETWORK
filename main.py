import json
import random
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
CONFIG = ROOT / "config.json"

STORIES = [
    {
        "title": "The New Kid In Town",
        "hook": "Nobody wanted to talk to the new kid.",
        "scenes": [
            "A new character arrives in town.",
            "Everyone ignores the newcomer.",
            "A mysterious event changes everything.",
            "The town discovers the newcomer's secret."
        ],
        "ending": "The newcomer becomes the town's unexpected hero."
    },
    {
        "title": "One Day Without Rules",
        "hook": "The mayor made one announcement that changed everything.",
        "scenes": [
            "The mayor announces an experiment.",
            "Residents start doing whatever they want.",
            "A disagreement creates chaos.",
            "One character finds a solution."
        ],
        "ending": "The town learns why rules matter."
    }
]


def create_folders():
    for folder in ["ideas", "scripts", "assets",
                   "voiceovers", "videos", "reports"]:
        (ROOT / folder).mkdir(exist_ok=True)


def generate_story():
    story = random.choice(STORIES)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    script = f"# {story['title']}\n\n"
    script += f"## Opening Hook\n{story['hook']}\n\n"

    for i, scene in enumerate(story["scenes"], 1):
        script += f"## Scene {i}\n{scene}\n\n"

    script += f"## Ending\n{story['ending']}\n"

    output = ROOT / "scripts" / f"story_{timestamp}.md"
    output.write_text(script, encoding="utf-8")

    print(f"Story created: {output.name}")


def main():
    print("AITOON NETWORK PRODUCTION ENGINE")

    if not CONFIG.exists():
        print("ERROR: config.json missing")
        return

    with open(CONFIG, encoding="utf-8") as file:
        config = json.load(file)

    create_folders()
    generate_story()

    print(f"Project: {config['project']}")
    print("Story generation complete.")
    print("Video generation: Not connected.")
    print("Publishing: Not connected.")


if __name__ == "__main__":
    main()
