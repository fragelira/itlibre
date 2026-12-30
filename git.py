import subprocess
from datetime import date

commands = [
    ["git", "add", "."],
    ["git", "commit", "-m", f"Update {date.today()}"],
    ["git", "push", "-u", "origin", "HEAD"]
]

for command in commands:
    subprocess.run(command, check=True)