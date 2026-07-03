import argparse
from pathlib import Path


def init_project():
    folders = [
        "backend/ingestion",
        "backend/detection",
        "backend/segmentation",
        "backend/tracking",
        "backend/rendering",
        "backend/shared",
        "assets/videos",
        "analysis",
        "uploads",
        "docs",
        "experiments",
        "tests",
    ]

    files = [
        "backend/main.py",
        "backend/ingestion/__init__.py",
        "backend/ingestion/video_ingestion.py",
        "README.md",
        "requirements.txt",
        ".gitignore",
    ]

    print("🚀 Initializing Project AURA...\n")

    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)
        print(f"✅ Folder created: {folder}")

    for file in files:
        Path(file).touch(exist_ok=True)
        print(f"📄 File created: {file}")

    print("\n🎉 Project initialized successfully!")


parser = argparse.ArgumentParser(description="Project AURA CLI")

parser.add_argument(
    "command",
    choices=["init"],
    help="Command to execute"
)

args = parser.parse_args()

if args.command == "init":
    init_project()