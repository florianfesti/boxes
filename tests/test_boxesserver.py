from __future__ import annotations

from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import parse_qsl, urljoin

import pytest
from lxml import html


@pytest.mark.parametrize(("name", "settings", "query"), [
    ("ABox", "x=100.0&spacing=0.5&outside=0&outside=1", ""),
    ("ABox", "x=137&y=100.0&outside=0&debug=0&debug=1", "?x=137&outside=0&debug=1"),
    ("FlexBox3", "c=1.0", ""),  # option --c has a different argparse destination
    ("Desksign", "label=", "?label="),
    ("Desksign", "label=DeskSign%0D%0ABoxes.py", ""),
    ("Desksign", "label=Oak+%26+pine%3DA%2BB", "?label=Oak+%26+pine%3DA%2BB"),
])
def test_save_to_url(name, settings, query, monkeypatch):
    monkeypatch.syspath_prepend(Path(__file__).resolve().parents[1])
    from boxes.generators.abox import ABox
    from boxes.generators.desksign import Desksign
    from boxes.generators.flexbox3 import FlexBox3

    # Keep the web server's parser and UI mode out of the CLI generator tests.
    with patch("boxes.ArgumentParser"), patch("boxes.generators.getAllBoxGenerators", return_value={}):
        from boxes.scripts.boxesserver import BServer
        server = BServer()
    server.boxes = {cls.__name__: cls for cls in (ABox, Desksign, FlexBox3)}
    start_response = Mock()
    env = {"PATH_INFO": "/" + name, "QUERY_STRING": settings + "&render=0"}
    list(server.serve(env, start_response))
    status, headers = start_response.call_args.args
    assert status == "303 See Other"
    assert urljoin("/boxes/" + name, dict(headers)["Location"]) == "/boxes/" + name + query

    # The saved URL must reopen the editor without another redirect.
    env["QUERY_STRING"] = query.lstrip("?")
    body = b"".join(server.serve(env, start_response))
    assert start_response.call_args.args[0] == "200 OK"
    form = html.fromstring(body).get_element_by_id("arguments")
    reopened = dict(form.form_values())
    for key, value in parse_qsl(env["QUERY_STRING"], keep_blank_values=True):
        assert reopened[key] == value
