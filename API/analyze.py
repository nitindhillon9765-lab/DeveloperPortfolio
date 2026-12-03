import json
from pathlib import Path
p = Path(__file__).parent
posts = json.loads((p / "posts.json").read_text())
profile = json.loads((p / "github_profile.json").read_text())
print("Total posts:", len(posts))
print("Unique users:", len({x["userId"] for x in posts}))
print("GitHub:", profile["login"])
print("Repositories:", profile["public_repos"])
