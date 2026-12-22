# ovos-stt-plugin-vosk documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

Offline speech recognition for OpenVoiceOS, with Vosk models that run on a CPU.

The small English model transcribes the sample `jfk.wav` as "and so my fellow americans ask not what your country can do for you ask what you can do for your country".

## Quickstart

```bash
uv pip install --prerelease=allow ovos-stt-plugin-vosk
```

Set the module in `mycroft.conf` and restart OpenVoiceOS:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-vosk-streaming"
  }
}
```

The plugin downloads the default model for your language. The [README](../README.md#configuration) lists every config key.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Models](models.md) | the default and the large model for each language, and how to pick one |
| [Python and HTTP](python.md) | streaming, a fixed list of phrases, and a transcription server |
