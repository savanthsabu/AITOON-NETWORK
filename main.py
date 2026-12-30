
import json
import random
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
CONFIG = ROOT / "config.json"
SCRIPTS = ROOT / "scripts"

CHARACTERS = [
    ("Alex", "the curious newcomer"),
    ("Mia", "the clever problem solver"),
    ("Noah", "the town troublemaker"),
    ("Lily", "the kind-hearted friend"),
    ("Ethan", "the ambitious student"),
    ("Zoe", "the mysterious neighbour"),
]

STORY_IDEAS = [
    {
        "title": "The New Kid Nobody Trusted",
        "problem": "A new resident arrives, but the whole town starts avoiding them.",
        "twist": "The newcomer knows something important about the town.",
        "ending": "The residents realise they judged someone without knowing their story."
    },
    {
        "title": "The Day Everyone Switched Jobs",
        "problem": "The mayor announces that everyone must try someone else's job.",
        "twist": "The town's most confident resident discovers that their new job is harder than expected.",
        "ending": "Everyone learns to appreciate the work others do."
    },
    {
        "title": "Our Neighbour Is Hiding Something",
        "problem": "A neighbour keeps receiving strange packages.",
        "twist": "The packages are connected to a surprise project for the town.",
        "ending": "The residents come together to finish the project."
    },
    {
        "title": "The Missing Town Trophy",
        "problem": "The town's famous competition trophy suddenly disappears.",
        "twist": "The person everyone suspects was actually trying to protect it.",
        "ending": "The truth comes out just before the competition."
    },
    {
        "title": "Nobody Wanted To Help The Mayor",
        "problem": "The mayor needs volunteers for an important town event.",
        "twist": "A character nobody expected steps forward with a clever plan.",
        "ending": "The entire town works together to make the event happen."
    }
]

def create_folders():
    for folder in ["ideas", "scripts", "assets",
                   "voiceovers", "videos", "reports"]:
        (ROOT / folder).mkdir(exist_ok=True)

def make_story():
    idea = random.choice(STORY_IDEAS)
    names = random.sample(CHARACTERS, 3)

    main_character = names[0][0]
    friend = names[1][0]
    other = names[2][0]

    scenes = [
        (
            "THE ARRIVAL",
            f"{main_character} arrives in town and notices something unusual."
        ),
        (
            "THE PROBLEM",
            f"{friend} explains what happened: {idea['problem']}"
        ),
        (
            "THE DISCOVERY",
            f"{other} discovers a clue. {idea['twist']}"
        ),
        (
            "THE CONFRONTATION",
            f"{main_character} confronts the situation while "
            f"{friend} tries to help."
        ),
        (
            "THE ENDING",
            idea["ending"]
        )
    ]

    dialogue = [
        f"{main_character}: Wait... why is everyone acting so strange?",
        f"{friend}: I was hoping you wouldn't notice.",
        f"{other}: You two need to see this!",
        f"{main_character}: Hold on. I think I understand what's happening.",
        f"{friend}: So what happens now?"
    ]

    return idea, main_character, scenes, dialogue

def generate_story():
    idea, character, scenes, dialogue = make_story()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    script = f"""# {idea['title']}

**AITOON NETWORK | In This World**

**Format:** Roblox town-life roleplay
**Target duration:** 30–60 seconds
**Main character:** {character}

## Opening Hook

"{idea['problem']}"

## Story Scenes

"""

    for index, (title, description) in enumerate(scenes, 1):
        script += f"### Scene {index}: {title}\n"
        script += f"{description}\n\n"

    script += "## Character Dialogue\n\n"

    for line in dialogue:
        script += f"- {line}\n"

    script += f"""

## Final Ending

{idea['ending']}

## Production Notes

- Visual style: Roblox town-life roleplay.
- Use clear character expressions and readable dialogue.
- Keep scene transitions easy to follow.
- Add captions for important dialogue.
- Do not use unrelated stock footage.
- Ending should feel satisfying and memorable.

## Quality Check

- [ ] Hook appears immediately.
- [ ] Characters have clear roles.
- [ ] Problem is understandable.
- [ ] Story has a reveal or turning point.
- [ ] Ending resolves the main problem.
- [ ] Video is checked before publishing.
"""

    output = SCRIPTS / f"story_{timestamp}.md"
    output.write_text(script, encoding="utf-8")

    print(f"Story created: {output.name}")
    print(f"Title: {idea['title']}")

def main():
    print("AITOON NETWORK STORY ENGINE V2")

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
