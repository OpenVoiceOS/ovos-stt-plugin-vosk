"""Choice of the model for a language tag. No model is downloaded or loaded."""
import json

import pytest

import ovos_stt_plugin_vosk as plugin
from ovos_stt_plugin_vosk import ModelContainer, VoskKaldiSTT


class _Recognizer:
    def __init__(self, model, sample_rate, words=None):
        self.model = model
        self.words = json.loads(words) if words else None


@pytest.fixture(autouse=True)
def _no_models(monkeypatch):
    monkeypatch.setattr(ModelContainer, "download_model",
                        staticmethod(lambda url: url.split("/")[-1]))
    monkeypatch.setattr(plugin, "KaldiModel", lambda path: path)
    monkeypatch.setattr(plugin, "KaldiRecognizer", _Recognizer)


@pytest.mark.parametrize("lang,model", [
    ("zh-CN", "vosk-model-small-cn-0.3.zip"),
    ("el-GR", "vosk-model-el-gr-0.7.zip"),
    ("vi-VN", "vosk-model-small-vn-0.3.zip"),
    ("en-IN", "vosk-model-small-en-in-0.4.zip"),
    ("en-US", "vosk-model-small-en-us-0.15.zip"),
    ("en", "vosk-model-small-en-us-0.15.zip"),
    ("pt-BR", "vosk-model-small-pt-0.3.zip"),
    ("cn", "vosk-model-small-cn-0.3.zip"),
    ("gr", "vosk-model-el-gr-0.7.zip"),
    ("vn", "vosk-model-small-vn-0.3.zip"),
])
def test_default_model(lang, model):
    stt = VoskKaldiSTT({"lang": lang})
    assert stt.model.get_engine(lang).model == model


def test_available_languages_are_language_codes():
    for engine in (VoskKaldiSTT, plugin.VoskKaldiStreamingSTT):
        assert {"zh", "el", "vi"} <= engine.available_languages
        assert not {"cn", "gr", "vn"} & engine.available_languages


def test_indian_and_us_english_have_their_own_engine():
    container = ModelContainer()
    assert container.get_engine("en-US").model == "vosk-model-small-en-us-0.15.zip"
    assert container.get_engine("en-IN").model == "vosk-model-small-en-in-0.4.zip"


@pytest.mark.parametrize("lang", ["en", "en-US"])
def test_unload_language(lang):
    stt = VoskKaldiSTT({"lang": "en-US"})
    stt.unload_language(lang)
    assert stt.model.engines == {}
    stt.unload_language(lang)


def test_vocabulary_methods_accept_a_full_tag():
    stt = VoskKaldiSTT({"lang": "en-US"})
    stt.enable_limited_vocabulary(["yes", "no"], "en-US")
    assert stt.model.get_engine("en-US").words == ["yes", "no"]
    stt.enable_full_vocabulary()
    assert stt.model.get_engine("en-US").words is None
