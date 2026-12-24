"""Extraction of a model archive. No network."""
import io
import shutil
import tarfile

import pytest

import ovos_stt_plugin_vosk as plugin


def _archive(path, *names):
    with tarfile.open(path, "w:gz") as tar:
        for name in names:
            info = tarfile.TarInfo(name)
            info.size = 4
            tar.addfile(info, io.BytesIO(b"data"))


@pytest.fixture
def extract(tmp_path, monkeypatch):
    def run(*names):
        source = tmp_path / "source.tar.gz"
        _archive(source, *names)
        monkeypatch.setattr(plugin, "download",
                            lambda url, file, session=None: shutil.copyfile(source, file))
        plugin.download_extract_tar("https://example.com/model.tar.gz",
                                    folder=str(tmp_path / "vosk"),
                                    tar_filename=str(tmp_path / "copy.tar.gz"),
                                    skill_folder_name="model")
    return run


def test_model_is_extracted_under_its_name(extract, tmp_path):
    extract("original/conf/model.conf")
    assert (tmp_path / "vosk" / "model" / "conf" / "model.conf").read_bytes() == b"data"


def test_members_stay_in_the_folder(extract, tmp_path):
    with pytest.raises(tarfile.TarError):
        extract("original/model.conf", "../other.conf")
    assert not (tmp_path / "other.conf").exists()
