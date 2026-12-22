"""Run the examples on the pages and compare them with the text. Exit 1 on a difference.

    python docs/check_examples.py

Run it in a venv that has the plugin. The first run downloads the small English model (40 MB).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from ovos_stt_plugin_vosk import LANG2BIGMODEL, LANG2MODEL, ModelContainer

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
SOURCE = (ROOT / "ovos_stt_plugin_vosk/__init__.py").read_text()

# Commands that this script does not run, with the reason.
NOT_RUN = {
    "uv pip install ovos-stt-plugin-vosk": "installs packages",
    "uv pip install --prerelease=allow ovos-stt-plugin-vosk": "installs packages",
    "uv pip install --prerelease=allow ovos-stt-http-server ovos-stt-plugin-vosk\n"
    "ovos-stt-server --engine ovos-stt-plugin-vosk --port 8080": "installs packages and starts a server",
    "curl --data-binary @jfk.wav -H 'Content-Type: audio/wav' 'http://localhost:8080/stt?lang=en-US'": "needs the server",
    "docker run -p 8080:8080 ghcr.io/openvoiceos/vosk-stt-http-server:dev": "needs Docker and an image",
}
# Device language -> code in LANG2MODEL, for the languages that need the `model` key.
OTHER_CODE = {"zh-CN": "cn", "el-GR": "gr", "vi-VN": "vn", "en-IN": "en-in"}
errors = []


def check(where, expected, found):
    if expected != found:
        errors.append(f"{where}\n  expected: {expected}\n  on page:  {found}")


def table(page, header):
    """The cells of each row of the table that starts with this header."""
    body = page.read_text().split(f"\n{header}\n")[1].split("\n\n")[0]
    return [[cell.strip(" `") for cell in row.strip("|").split("|")] for row in body.splitlines()[1:]]


for page in PAGES:
    blocks = re.findall(r"^```(\w+)\n(.*?)\n```$", page.read_text(), re.S | re.M)
    for i, (kind, text) in enumerate(blocks):
        if kind == "python":
            run = subprocess.run([sys.executable, "-c", text], cwd=ROOT, capture_output=True, text=True)
            output = [line for line in run.stdout.splitlines() if " - INFO - " not in line]
            if run.returncode:
                errors.append(f"{page.name}: {run.stderr[-500:]}")
            check(f"{page.name}: output of the example", output, blocks[i + 1][1].splitlines())
        elif kind == "json":
            module = json.loads(text)["stt"]["module"]
            check(f"{page.name}: module exists", True, f'"{module}" = "' in (ROOT / "pyproject.toml").read_text())
        elif kind == "bash":
            print(f"NOT RUN ({NOT_RUN.get(text, 'unknown')}): {text}")
            check(f"{page.name}: command is in NOT_RUN", True, text in NOT_RUN)

defaults = {key: default.lower() or None for key, default in re.findall(r'config\.get\("(\w+)"(?:, (\w+))?\)', SOURCE)}
keys = {row[0]: row[1] for row in table(ROOT / "README.md", "| Key | Default | Effect |")}
check("README.md: config keys", sorted([*defaults, "lang"]), sorted(keys))
check("README.md: default of verbose", defaults["verbose"], keys["verbose"])

models = ROOT / "docs/models.md"
rows = table(models, "| Language | Code | Default model | Large model |")
check("models.md: models", sorted([code, model, LANG2BIGMODEL.get(code, "none")] for code, model in LANG2MODEL.items()),
      sorted(row[1:] for row in rows if row[1] != "none"))

ModelContainer.download_model = staticmethod(lambda url: url.split("/")[-1])
expected = []
for tag, code in OTHER_CODE.items():
    try:
        without = ModelContainer.download_language(tag)
    except ValueError:
        without = "error"
    expected.append([tag, without, LANG2MODEL[code]])
check("models.md: languages that need the key", expected,
      table(models, "| Device language | Without `model` | Set `model` to |"))

check("index.md: page list", sorted(p.name for p in PAGES[1:] if p.name != "index.md"),
      sorted(re.findall(r"^\| \[[^]]+\]\((\w+\.md)\)", (ROOT / "docs/index.md").read_text(), re.M)))

print("\n".join(errors) or "OK")
sys.exit(bool(errors))
