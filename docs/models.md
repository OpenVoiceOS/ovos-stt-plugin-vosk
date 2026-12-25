# Models
<!-- agent-hint
covers: which Vosk model each language uses, and how to pick another one
source: ovos_stt_plugin_vosk/__init__.py:LANG2MODEL, ovos_stt_plugin_vosk/__init__.py:LANG2BIGMODEL
generated: no
verify: python docs/check_examples.py
see: python.md
-->

This page helps you pick a model. With no `model` key, the plugin uses the default model for the language.

## Pick a model

Set `model` to one of these:

1. A name from the table below, such as `"vosk-model-en-us-aspire-0.2.zip"`.
2. The download URL of any model in the [Vosk model list](https://alphacephei.com/vosk/models). Use this for a language that has no model in the table, such as Hindi.
3. The path of an unzipped model folder. Use this for a device with no internet.

Set `lang` to the language of the model when it differs from the language of the device. The `model` key serves only that language: a request in another language uses the default model of that language.

The Vosk project makes its small models for phones and the Raspberry Pi, and its large models for servers. A large model needs more memory and a longer download. The Vosk model list shows the size, the word error rate and the license of the models that it lists. It does not list every model of the table.

## Names that the plugin knows

`LANG2MODEL` and `LANG2BIGMODEL` in the source hold these names, and `docs/check_examples.py` compares the table with them.

| Language | Code | Default model | Large model |
| :--- | :--- | :--- | :--- |
| Portuguese | `pt` | `vosk-model-small-pt-0.3.zip` | none |
| Spanish | `es` | `vosk-model-small-es-0.3.zip` | none |
| French | `fr` | `vosk-model-small-fr-pguyot-0.3.zip` | `kaldi-generic-fr-tdnn_f-r20191016.tar.xz` |
| Italian | `it` | `vosk-model-small-it-0.22.zip` | `vosk-model-it-0.22.zip` |
| German | `de` | `vosk-model-small-de-0.15.zip` | `vosk-model-de-0.6.zip` |
| Dutch | `nl` | `vosk-model-nl-spraakherkenning-0.6-lgraph.zip` | `vosk-model-nl-spraakherkenning-0.6.zip` |
| Danish (da-DK) | none | none | none |
| Kabyle (kab) | none | none | none |
| Hindi (hi-IN) | none | none | none |
| Bengali (bn-IN) | none | none | none |
| Marwari (mwr) | none | none | none |
| Arabic | `ar` | `vosk-model-ar-mgb2-0.4.zip` | none |
| Catalan | `ca` | `vosk-model-small-ca-0.4.zip` | none |
| Chinese | `cn` | `vosk-model-small-cn-0.3.zip` | `vosk-model-cn-0.1.zip` |
| English (US) | `en` | `vosk-model-small-en-us-0.15.zip` | `vosk-model-en-us-aspire-0.2.zip` |
| English (India) | `en-in` | `vosk-model-small-en-in-0.4.zip` | `vosk-model-en-in-0.4.zip` |
| Persian | `fa` | `vosk-model-small-fa-0.5.zip` | `vosk-model-fa-0.5.zip` |
| Greek | `gr` | `vosk-model-el-gr-0.7.zip` | none |
| Russian | `ru` | `vosk-model-small-ru-0.15.zip` | `vosk-model-ru-0.10.zip` |
| Tagalog | `tl` | `vosk-model-tl-ph-generic-0.6.zip` | none |
| Turkish | `tr` | `vosk-model-small-tr-0.3.zip` | none |
| Vietnamese | `vn` | `vosk-model-small-vn-0.3.zip` | none |

Portuguese covers pt-PT and pt-BR, and Spanish covers es-CO, because the plugin uses the language part of the tag. A language with "none" has no model in the plugin.

The defaults for Greek, Arabic, Tagalog and Dutch are not small models, so the first download takes longer.

The default French, Dutch and Tagalog models have a non-commercial license (CC-BY-NC-SA).

The large English model of the table makes more errors than the default small one, by the word error rates of the Vosk model list. For better English, set `model` to `"https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip"` (about 1.9 GB). See issue [#51](https://github.com/OpenVoiceOS/ovos-stt-plugin-vosk/issues/51).

## Languages that need the `model` key

The plugin finds the default model by the language part of the tag, and some codes in the table differ from the standard tag. Without a `model` key, these languages fail with `ValueError: unsupported language`, or get another model. Issues [#44](https://github.com/OpenVoiceOS/ovos-stt-plugin-vosk/issues/44) and [#45](https://github.com/OpenVoiceOS/ovos-stt-plugin-vosk/issues/45) track this.

| Device language | Without `model` | Set `model` to |
| :--- | :--- | :--- |
| `zh-CN` | error | `vosk-model-small-cn-0.3.zip` |
| `el-GR` | error | `vosk-model-el-gr-0.7.zip` |
| `vi-VN` | error | `vosk-model-small-vn-0.3.zip` |
| `en-IN` | `vosk-model-small-en-us-0.15.zip` | `vosk-model-small-en-in-0.4.zip` |

---
[Home](index.md) · [Python and HTTP →](python.md)
