"""Typed route contracts for the YouTube connector's POA surface."""
from __future__ import annotations

from urirun_connectors_toolkit.contract_gate import Contract


_HEAD = {"ok": "const:true", "connector": "const:youtube"}
_BINDING_INPUT = {"account_id": "?str", "channel_id": "?str", "environment": "?str"}


CONTRACTS: dict[str, Contract] = {
    "environment/query/status": Contract(
        version="v1",
        effect="query",
        inp=_BINDING_INPUT,
        out={**_HEAD, "action": "const:environment-status", "binding": "obj"},
        errors=("precondition-unmet",),
    ),
    "channel-draft/command/prepare": Contract(
        version="v1",
        effect="command",
        reversible=False,
        inp={"launch_pack": "?obj", **_BINDING_INPUT},
        out={
            **_HEAD,
            "action": "const:channel-draft-prepare",
            "published": "const:false",
            "content_hash": "str",
            "draft": "obj",
            "binding": "obj",
            "external_effects": ["str"],
        },
        errors=("precondition-unmet",),
    ),
    "transcript/query/fetch": Contract(
        version="v1", effect="query",
        inp={"url": "str", "lang": "?str", "format": "?str"},
        out={**_HEAD, "action": "str", "url": "str", "lang": "str", "ext": "str", "segment_count": "int", "transcript": "str"},
        errors=("precondition-unmet", "unreachable"),
    ),
    "video/query/metadata": Contract(
        version="v1", effect="query", inp={"url": "str"},
        out={**_HEAD, "action": "str", "url": "str", "id": "str", "title": "str", "channel": "str", "duration": "any", "view_count": "any", "like_count": "any", "upload_date": "any", "tags": ["str"], "chapters": ["obj"], "description": "str"},
        errors=("precondition-unmet", "unreachable"),
    ),
    "highlights/query/extract": Contract(
        version="v1", effect="query",
        inp={"url": "str", "lang": "?str", "max_items": "?int"},
        out={**_HEAD, "action": "str", "url": "str", "source": "str", "highlight_count": "int", "highlights": ["obj"]},
        errors=("precondition-unmet", "unreachable"),
    ),
}
