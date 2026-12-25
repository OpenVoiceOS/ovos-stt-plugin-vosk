# ovos-stt-plugin-vosk

OpenVoiceOS speech-to-text plugin for Vosk (Kaldi) models, with a batch class and a streaming class.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_stt_plugin_vosk/__init__.py` | the whole plugin |
| `test/end2end/` | direct transcription, and the listener on ovoscope |
| `jfk.wav` | the sample that the docs examples use |
| `docs/` | user pages, index in `docs/index.md`, and the script that checks them |

In `__init__.py`:

- `LANG2MODEL` and `LANG2BIGMODEL` map a language code to a model name. `VoskSTTConfig` is made from them.
- `ModelContainer` downloads and loads models, and holds one recognizer for each language.
- `VoskKaldiSTT` is the entry point `ovos-stt-plugin-vosk`. `VoskKaldiStreamingSTT` is `ovos-stt-plugin-vosk-streaming`. Both are in the group `opm.stt`.

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test
```

The tests download the small English model (about 40 MB) on the first run.

## Rules

- Open pull requests against `dev`. Never edit `version.py`: the release workflow writes it.
- `ModelContainer` stores each recognizer under the language part of the tag (`en`, not `en-US`).
- When you change `LANG2MODEL` or `LANG2BIGMODEL`, change the table in `docs/models.md`. `docs/check_examples.py` compares the two.
- After a change of a page or of the plugin, run `.venv/bin/python docs/check_examples.py`. It runs the examples on the pages and compares the output. Add each command that it cannot run to `NOT_RUN` in the script.
