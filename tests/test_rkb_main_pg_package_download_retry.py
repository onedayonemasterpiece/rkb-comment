import ast
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath
from unittest.mock import patch

import pytest

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebooks/main/rkb-vk-comments-monitor.ipynb"

def _production_download_one():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    source = next("".join(cell["source"]) for cell in notebook["cells"]
                  if cell.get("cell_type") == "code"
                  and "def download_one(" in "".join(cell["source"]))
    tree = ast.parse(source)
    names = {"package_url", "download_one", "sha256_file"}
    functions = [node for node in tree.body
                 if isinstance(node, ast.FunctionDef) and node.name in names]
    assert {node.name for node in functions} == names
    namespace = {"hashlib": hashlib, "os": os, "time": time, "urllib": urllib,
                 "Path": Path, "PurePosixPath": PurePosixPath}
    module = ast.Module(body=functions, type_ignores=[])
    exec(compile(module, str(NOTEBOOK), "exec"), namespace)
    return namespace["download_one"]

class _Response:
    status = 200

    def __init__(self, data):
        self.data = data
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def geturl(self):
        return "https://mirror.invalid/fixture.deb"

    def read(self, size):
        data, self.data = self.data[:size], self.data[size:]
        return data


def _item(data):
    return {"filename": "pool/fixture.deb", "name": "fixture-pkg",
            "source": "ubuntu-snapshot:noble", "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def _http_error(status):
    return urllib.error.HTTPError("https://packages.invalid/fixture.deb",
                                  status, "gateway", {}, None)


def test_transient_504_then_valid_https_response_succeeds(tmp_path):
    data = b"pinned-package-fixture"
    download_one = _production_download_one()
    with patch("urllib.request.urlopen", side_effect=[_http_error(504), _Response(data)]) as opened, \
         patch("time.sleep") as sleep:
        result = download_one(_item(data), tmp_path)
    target = tmp_path / "fixture.deb"
    assert result == {"name": "fixture-pkg", "bytes": len(data), "reused": False}
    assert target.read_bytes() == data
    assert target.stat().st_size == len(data)
    assert hashlib.sha256(target.read_bytes()).hexdigest() == hashlib.sha256(data).hexdigest()
    assert opened.call_count == 2
    assert opened.call_args_list[0].args[0] is opened.call_args_list[1].args[0]
    assert all(call.kwargs["timeout"] == 60 for call in opened.call_args_list)
    assert [call.args[0] for call in sleep.call_args_list] == [1]


def test_three_504s_fail_with_package_and_status_without_final_file(tmp_path):
    download_one = _production_download_one()
    errors = [_http_error(504) for _ in range(3)]
    with patch("urllib.request.urlopen", side_effect=errors) as opened, \
         patch("time.sleep") as sleep:
        with pytest.raises(RuntimeError, match="fixture-pkg.*504") as failure:
            download_one(_item(b"fixture"), tmp_path)
    assert opened.call_count == 3
    assert failure.value.__cause__ is errors[-1]
    assert [call.args[0] for call in sleep.call_args_list] == [1, 2]
    assert not (tmp_path / "fixture.deb").exists()
    assert not (tmp_path / ".fixture.deb.part").exists()


def test_404_is_not_retried_or_slept(tmp_path):
    download_one = _production_download_one()
    error = _http_error(404)
    with patch("urllib.request.urlopen", side_effect=error) as opened, \
         patch("time.sleep") as sleep:
        with pytest.raises(urllib.error.HTTPError) as failure:
            download_one(_item(b"fixture"), tmp_path)
    assert failure.value is error
    opened.assert_called_once()
    sleep.assert_not_called()
    assert not (tmp_path / "fixture.deb").exists()