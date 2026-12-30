
import json
import random
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).parent
CONFIG = ROOT / "config.json"
SCRIPTS = ROOT / "scripts"
REPORTS = ROOT / "reports"

CHARACTERS = [
    "Alex", "Mia", "Noah", "Lily", "Ethan", "Zoe",
    "Lucas", "Chloe", "Ryan", "Sophie"
]

STORIES = [
    {
        "title": "The New Kid Nobody Trusted",
        "problem": "A new resident arrives, but everyone avoids them.",
        "clue": "A strange message reveals that the newcomer knows the town's biggest secret.",
        "reveal": "The newcomer was trying to warn everyone about a problem nobody noticed.",
        "ending": "The residents apologise and welcome the newcomer.",
        "mood": "realisation"
    },
    {
        "title": "The Secret Behind The New House",
        "problem": "A family moves into the town's oldest house.",
        "clue": "The neighbours hear strange sounds coming from inside.",
        "reveal": "The family has been secretly restoring the abandoned community centre.",
        "ending": "The town gathers to celebrate its reopening.",
        "mood": "happy"
    },
    {
        "title": "Nobody Invited Him",
        "problem": "Everyone prepares for a huge town celebration, but one resident is left out.",
        "clue": "A friend discovers that the resident has been preparing something alone.",
        "reveal": "They were making a surprise gift for the entire town.",
        "ending": "Everyone realises how badly they treated their friend.",
        "mood": "sad"
    },
    {
        "title": "The Missing Town Trophy",
        "problem": "The town competition trophy disappears.",
        "clue": "A suspicious resident is seen near the competition hall.",
        "reveal": "The resident moved the trophy to protect it from being damaged.",
        "ending": "The competition begins and everyone learns not to jump to conclusions.",
        "mood": "realisation"
    },
    {
        "title": "The Mayor's Impossible Challenge",
        "problem": "The mayor announces a challenge nobody believes they can complete.",
        "clue": "Three residents discover different pieces of the solution.",
        "reveal": "Their individual ideas work only when combined.",
        "ending": "The whole town celebrates their achievement.",
        "mood": "happy"
    },
    {
        "title": "The Friend Who Disappeared",
        "problem": "A close friend suddenly stops appearing around town.",
        "clue": "Two residents find a note explaining that something has gone wrong.",
        "reveal": "The friend has been dealing with a difficult situation alone.",
        "ending": "The friends come together and offer their support.",
        "mood": "sad"
    }
]


def create_folders():
    for folder in [SCRIPTS, REPORTS]:
        folder.mkdir(parents=True, exist_ok=True)


def choose_characters():
    return random.sample(CHARACTERS, 3)


def make_scenes(names, story):
    main, friend, neighbour = names

    return [
        {
            "scene": 1,
            "name": "OPENING HOOK",
            "time": "0-5 seconds",
            "action": f"{main} enters the town and notices something unusual.",
            "dialogue": f"{main}: Wait... what's going on here?",
            "narration": story["problem"],
            "camera": "Use the established reference-video camera and framing style.",
            "music": "Numbers by Temporex"
        },
        {
            "scene": 2,
            "name": "THE PROBLEM",
            "time": "5-11 seconds",
            "action": f"{friend} approaches {main} and explains the situation.",
            "dialogue": f"{friend}: Something strange has been happening. {story['problem']}",
            "narration": "The situation quickly becomes more complicated.",
            "camera": "Maintain the reference camera language during character interaction.",
            "music": "Numbers by Temporex"
        },
        {
            "scene": 3,
            "name": "THE CLUE",
            "time": "11-18 seconds",
            "action": f"{neighbour} discovers something important and calls the others.",
            "dialogue": f"{neighbour}: Guys! You need to see this!",
            "narration": story["clue"],
            "camera": "Show the discovery clearly using the reference framing style.",
            "music": "Numbers by Temporex"
        },
        {
            "scene": 4,
            "name": "THE REALISATION",
            "time": "18-26 seconds",
            "action": f"{main} understands what really happened and explains it.",
            "dialogue": f"{main}: Wait... now it all makes sense!",
            "narration": story["reveal"],
            "camera": "Follow the established reference style for the reveal.",
            "music": "Hey Kids"
        },
        {
            "scene": 5,
            "name": "THE ENDING",
            "time": "26-35 seconds",
            "action": f"{main}, {friend} and {neighbour} respond to the truth.",
            "dialogue": f"{friend}: I can't believe we didn't realise it earlier!",
            "narration": story["ending"],
            "camera": "Use the reference style for the final character interaction.",
            "music": (
                "Fallen Down"
                if story["mood"] == "sad"
                else "Hey Kids"
            )
        }
    ]


def build_story(story, index):
    names = choose_characters()
    scenes = make_scenes(names, story)

    return {
        "project": "AITOON NETWORK",
        "format": "YouTube Shorts",
        "series": "In This World",
        "story_number": index,
        "title": story["title"],
        "target_duration_seconds": 35,
        "visual_style": "Match the supplied Roblox animation reference.",
        "characters": names,
        "mood": story["mood"],
        "scenes": scenes,
        "audio_rules": {
            "default_music": "Numbers by Temporex",
            "realisation_music": "Hey Kids",
            "sad_ending_music": "Fallen Down",
            "music_overlap": False,
            "transitions": "Fade out the current track before fading in the next. Never overlap music tracks.",
            "narration": "Adam voice target",
            "voice_processing": "Process generated narration audio at 1.3x speed, then export it for normal 1.0x playback in the final video."
        },
        "production_rules": [
            "Use actual animated Roblox characters.",
            "Do not make a slideshow of generated pictures.",
            "Character actions must visibly match the story.",
            "Keep character identities consistent.",
            "Use the reference animation, camera and editing style.",
            "Do not invent camera movements that contradict the reference.",
            "Keep dialogue and narration understandable.",
            "Check the finished video before publishing."
        ]
    }


def save_story(data, timestamp):
    number = data["story_number"]
    filename = f"story_{timestamp}_{number}"

    json_path = SCRIPTS / f"{filename}.json"
    md_path = SCRIPTS / f"{filename}.md"

    json_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    lines = [
        f"# {data['title']}",
        "",
        "**AITOON NETWORK | In This World**",
        "",
        f"Duration: {data['target_duration_seconds']} seconds",
        f"Characters: {', '.join(data['characters'])}",
        f"Mood: {data['mood']}",
        "",
        "## Scenes",
        ""
    ]

    for scene in data["scenes"]:
        lines.extend([
            f"### Scene {scene['scene']}: {scene['name']}",
            f"**Time:** {scene['time']}",
            f"**Action:** {scene['action']}",
            f"**Dialogue:** {scene['dialogue']}",
            f"**Narration:** {scene['narration']}",
            f"**Camera:** {scene['camera']}",
            f"**Music:** {scene['music']}",
            ""
        ])

    lines.extend([
        "## Audio Rules",
        "",
        f"Default music: {data['audio_rules']['default_music']}",
        f"Realisation: {data['audio_rules']['realisation_music']}",
        f"Sad ending: {data['audio_rules']['sad_ending_music']}",
        f"Narration: {data['audio_rules']['narration']}",
        f"Voice processing: {data['audio_rules']['voice_processing']}",
        "",
        "## Production Rules",
        ""
    ])

    lines.extend(f"- {rule}" for rule in data["production_rules"])

    md_path.write_text("\n".join(lines), encoding="utf-8")

    return json_path.name, md_path.name


def main():
    print("AITOON NETWORK STORY ENGINE V3")
    print("--------------------------------")

    if not CONFIG.exists():
        raise FileNotFoundError("config.json is missing.")

    config = json.loads(CONFIG.read_text(encoding="utf-8"))

    create_folders()

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

    selected = random.sample(STORIES, 2)
    completed = []

    for index, story in enumerate(selected, 1):
        data = build_story(story, index)
        json_file, md_file = save_story(data, timestamp)

        completed.append({
            "title": story["title"],
            "json": json_file,
            "markdown": md_file
        })

        print(f"Created story {index}: {story['title']}")

    report = {
        "project": config.get("project", "AITOON NETWORK"),
        "timestamp_utc": timestamp,
        "stories_created": len(completed),
        "stories": completed,
        "video_generation": "NOT CONNECTED",
        "youtube_publishing": "NOT CONNECTED"
    }

    report_path = REPORTS / f"report_{timestamp}.json"
    report_path.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print("--------------------------------")
    print("Stories created: 2")
    print("Video generation: NOT CONNECTED")
    print("Publishing: NOT CONNECTED")
    print("Story engine completed.")


if __name__ == "__main__":
    main()
