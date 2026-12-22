# Python and HTTP
<!-- agent-hint
covers: how to stream audio, limit recognition to fixed phrases, and serve the plugin over HTTP
source: ovos_stt_plugin_vosk/__init__.py:VoskKaldiSTT, ovos_stt_plugin_vosk/__init__.py:VoskKaldiStreamingSTT
generated: no
verify: python docs/check_examples.py
see: models.md
-->

This page shows how to use the plugin outside the OpenVoiceOS listener. Run the examples from a clone of this repository, which has the sample `jfk.wav`.

```bash
uv pip install --prerelease=allow ovos-stt-plugin-vosk
```

This page needs prereleases. The stable `ovos-plugin-manager` can return the text of a stream before all of the audio is processed: 2.3.0a1 is the first release that waits. The stable `ovos-stt-http-server` does not start with this plugin in a clean environment, because `pkg_resources` is missing.

## Stream audio

`VoskKaldiStreamingSTT` transcribes while the audio arrives. `VoskKaldiSTT` can also listen for a fixed list of phrases, which helps when you expect a short command. `[unk]` stands for any other word.

```python
from ovos_plugin_manager.utils.audio import AudioData
from ovos_stt_plugin_vosk import VoskKaldiSTT, VoskKaldiStreamingSTT
from ovos_utils.log import LOG

LOG.set_level("ERROR")
audio = AudioData.from_file("jfk.wav")

stream = VoskKaldiStreamingSTT({"lang": "en-US"})
stream.stream_start("en-US")
pcm = audio.get_raw_data(16000, 2)  # 16 kHz, 16-bit, mono
for i in range(0, len(pcm), 8000):
    stream.stream_data(pcm[i:i + 8000])
print(stream.stream_stop())

stt = VoskKaldiSTT({"lang": "en-US"})
stt.enable_limited_vocabulary(["ask what you can do", "[unk]"], "en")
print(stt.execute(audio, "en-US"))
```

```text
and so my fellow americans ask not what your country can do for you ask what you can do for your country
[unk] ask what what you can [unk] can do you ask what you can do [unk]
```

Give `enable_limited_vocabulary` the language part of the tag, `"en"` and not `"en-US"` (issue [#47](https://github.com/OpenVoiceOS/ovos-stt-plugin-vosk/issues/47)). `enable_full_vocabulary("en")` goes back to free speech. A phrase list needs a model with a dynamic graph: most small models and the `lgraph` models. The other large models have a fixed vocabulary.

## Serve it over HTTP

[ovos-stt-server](https://github.com/OpenVoiceOS/ovos-stt-server) serves any speech-to-text plugin. A small device can then use a large model on another machine. The server reads the model from the `stt` block in the `mycroft.conf` of that machine.

```bash
uv pip install --prerelease=allow ovos-stt-http-server ovos-stt-plugin-vosk
ovos-stt-server --engine ovos-stt-plugin-vosk --port 8080
```

In a second terminal, send 16 kHz, 16-bit mono audio. For another format, add `sample_rate` and `sample_width` to the URL:

```bash
curl --data-binary @jfk.wav -H 'Content-Type: audio/wav' 'http://localhost:8080/stt?lang=en-US'
```

The answer is the first line of the output above.

### Docker

The image `ghcr.io/openvoiceos/vosk-stt-http-server:dev` runs the same server on port 8080. It is for amd64 only, and it holds older versions of the server and the plugin than PyPI.

```bash
docker run -p 8080:8080 ghcr.io/openvoiceos/vosk-stt-http-server:dev
```

[ovos-docker-stt](https://github.com/OpenVoiceOS/ovos-docker-stt) has a Dockerfile to build an image from the PyPI packages.

---
[← Models](models.md) · [Home](index.md)
