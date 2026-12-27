"""Check the plugin manifests and the skill frontmatter."""
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
plugin = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
assert market["plugins"][0]["name"] == plugin["name"], "plugin names differ"

skill = root / "skills/iniciar-projeto/SKILL.md"
text = skill.read_text(encoding="utf-8")
match = re.match(r"---\n(.*?)\n---\n", text, re.S)
assert match, "SKILL.md has no frontmatter"
fields = dict(line.split(": ", 1) for line in match.group(1).splitlines())
assert fields["name"] == skill.parent.name, "skill name differs from its folder"
assert 0 < len(fields["description"]) <= 1024, "description must have 1 to 1024 characters"
print("OK")
