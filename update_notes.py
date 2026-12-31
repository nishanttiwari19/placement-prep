import urllib.request
import json
import datetime
import random

# Fallback tips agar API kabhi slow/down ho
FALLBACK_TIPS = [
    "Keep functions small and focused on a single task.",
    "Always handle edge cases before optimizing for speed.",
    "Use meaningful variable names; comments explain why, code explains what.",
    "Git commit early, commit often, with clear messages.",
    "Test your APIs with invalid payloads, not just happy paths.",
    "Cache expensive operations where data doesn't change frequently.",
    "Premature optimization is the root of all evil. Make it work first.",
    "Document setup steps in README so future-you doesn't struggle."
]

def get_daily_note():
    try:
        req = urllib.request.Request(
            "https://api.adviceslip.com/advice",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            return data["slip"]["advice"]
    except Exception:
        return random.choice(FALLBACK_TIPS)

def main():
    today = datetime.datetime.utcnow().strftime("%d %b %Y")
    note = get_daily_note()
    entry = f"- **{today}:** {note}\n"

    try:
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        content = "# Placement Prep\n\nDaily notes, DSA patterns, and core CS concepts.\n\n## Log\n\n"

    if "## Log" not in content:
        content += "\n## Log\n\n"

    if f"**{today}:**" not in content:
        content += entry
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == "__main__":
    main()
