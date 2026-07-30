from __future__ import annotations

import pytest

pytest.importorskip("urirun_connectors_toolkit.contract_gate")

from urirun_connector_youtube import core  # noqa: E402
from urirun_connector_youtube.contracts import CONTRACTS  # noqa: E402
from urirun_connectors_toolkit.contract_gate import conform  # noqa: E402
from urirun_contract.contract_lint import lint_handler_signatures  # noqa: E402


def test_contracts_conform():
    conform(CONTRACTS)


def test_contracts_match_live_handler_signatures():
    problems = lint_handler_signatures(CONTRACTS, core.urirun_bindings(), conn_uri=core.conn.uri)
    assert problems == []


def test_bindings_carry_effect_and_reversibility():
    binding = core.urirun_bindings()["bindings"]["youtube://host/channel-draft/command/prepare"]
    contract = binding["meta"]["contract"]
    assert contract["effect"] == "command"
    assert contract["reversible"] is False
    assert contract["output"]["published"] == "const:false"
