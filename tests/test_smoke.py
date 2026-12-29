# Copyright (c) 2026 Uno Kim / AMEVA Foundation. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""Import and dataclass smoke tests (the package must stay importable on Python 3.8)."""
import dataclasses
import importlib
import pkgutil
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pytest

import ameva_component
from ameva_component.identity import PROTOCOL_COMPONENT, ComponentInfo


def test_every_module_imports():
    names = [m.name for m in pkgutil.iter_modules(ameva_component.__path__)]
    assert len(names) >= 14
    for name in names:
        importlib.import_module("ameva_component." + name)


def test_version_matches_metadata():
    text = (Path(__file__).parent.parent / "pyproject.toml").read_text(encoding="utf-8")
    assert ameva_component.__version__ == re.search(r'^version = "(.+)"$', text, re.M).group(1)


@pytest.mark.parametrize("component_id", ["amv-llamacpp", "termux-llamacpp"])
def test_component_id_accepts_current_and_former_prefix(component_id):
    ComponentInfo(PROTOCOL_COMPONENT, component_id, "llm", "1.0.0", ("llm.chat",)).validate()


@pytest.mark.parametrize("component_id", ["llamacpp", "other-llamacpp", "", "xamv-llamacpp"])
def test_component_id_rejects_other_prefixes(component_id):
    with pytest.raises(ValueError, match="component_id must start with"):
        ComponentInfo(PROTOCOL_COMPONENT, component_id, "llm", "1.0.0", ("llm.chat",)).validate()


def test_dataclasses_do_not_require_slots():
    # slots=True needs Python 3.10; the classes must be plain dataclasses.
    for name in ("identity", "instance", "manifest"):
        mod = importlib.import_module("ameva_component." + name)
        classes = [c for c in vars(mod).values()
                   if isinstance(c, type) and dataclasses.is_dataclass(c) and c.__module__ == mod.__name__]
        assert classes, name
        for cls in classes:
            assert "__slots__" not in cls.__dict__, cls
