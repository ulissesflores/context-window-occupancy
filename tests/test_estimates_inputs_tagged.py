"""Lock the claim that every input of the estimates is tagged and located.

The README says that every input of ``configs/estimates_inputs.json`` is tagged ``FACT``,
``SPEC`` or ``ASSUMPTION`` and carries its locator. This test walks the file and fails on an
entry that holds a ``value`` and whose ``kind`` is another value or whose ``src`` (source key)
or ``loc`` (locator) is blank. It does not check that a source key exists elsewhere, nor entries
without a ``value`` wrapper; the expected count of 37 entries makes a dropped entry fail.

The file is outside the seal on purpose: it was added after the seal of version 0.1.0 and does not
change a sealed byte.
"""

import json

from conftest import RAIZ

KINDS = {"FACT", "SPEC", "ASSUMPTION"}


def _inputs(node, path=""):
    """Yield ``(path, entry)`` for every dictionary that holds a ``value``."""
    if isinstance(node, dict):
        if "value" in node:
            yield path, node
            return
        for key, child in node.items():
            if not key.startswith("_"):
                yield from _inputs(child, f"{path}/{key}")


def test_every_input_is_tagged_and_located():
    """Check ``kind``, ``src`` and ``loc`` on every input of the estimates."""
    data = json.loads((RAIZ / "configs" / "estimates_inputs.json").read_text(encoding="utf-8"))
    entries = list(_inputs(data))
    assert len(entries) == 37
    bad = [
        path
        for path, entry in entries
        if entry.get("kind") not in KINDS
        or not str(entry.get("src", "")).strip()
        or not str(entry.get("loc", "")).strip()
    ]
    assert bad == []
