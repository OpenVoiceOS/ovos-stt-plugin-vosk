# ovos-stt-plugin-vosk
<!-- agent-hint
covers: what the Vosk STT plugin does, how to install it, and every config key with its default
source: ovos_stt_plugin_vosk/__init__.py, pyproject.toml
generated: no
verify: python docs/check_examples.py
see: docs/index.md
-->

An [OpenVoiceOS](https://github.com/OpenVoiceOS) speech-to-text plugin for [Vosk](https://alphacephei.com/vosk/). It turns speech into text on your own device, with no cloud service. It can transcribe after the recording ends or while you speak.

## Install

```bash
uv pip install ovos-stt-plugin-vosk
```

Run it in the environment that runs OpenVoiceOS. The `vosk` package has wheels for Linux, Windows and macOS, and none for Alpine Linux (musl).

## Configuration

Add this block to `mycroft.conf`, then restart OpenVoiceOS:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-vosk"
  }
}
```

The plugin downloads the default model for the language of the device on the first start, and keeps it in `~/.local/share/vosk`. After that it works offline. Chinese, Greek and Vietnamese need the `model` key: see [Models](docs/models.md#languages-that-need-the-model-key).

The package has two plugins:

| Module | When it transcribes |
| :--- | :--- |
| `ovos-stt-plugin-vosk` | after the recording ends |
| `ovos-stt-plugin-vosk-streaming` | while you speak |

Every key is optional. The keys go in a section with the name of the module, inside `stt`:

| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | the default model for `lang` | A model name from [Models](docs/models.md), a download URL, or the path of an unzipped model folder. |
| `lang` | the `lang` of `mycroft.conf` | The language of the model. |
| `verbose` | `false` | Streaming module only: writes each partial transcription to the log. |
| `model_folder` | none | The same as `model`. It wins when both are set. |

## Example

From a clone of this repository, which has the sample `jfk.wav`:

```python
from ovos_plugin_manager.utils.audio import AudioData
from ovos_stt_plugin_vosk import VoskKaldiSTT

stt = VoskKaldiSTT({"lang": "en-US"})
print(stt.execute(AudioData.from_file("jfk.wav"), "en-US"))
```

```text
and so my fellow americans ask not what your country can do for you ask what you can do for your country
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Models](docs/models.md) | the default and the large model for each language, and how to pick one |
| [Python and HTTP](docs/python.md) | streaming, a fixed list of phrases, and a server with or without Docker |

The [technical manual](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/) compares the OpenVoiceOS speech-to-text plugins.

## License

[Apache License 2.0](LICENSE). Each model has its own license. The default French, Dutch and Tagalog models have a non-commercial license (CC-BY-NC-SA).
