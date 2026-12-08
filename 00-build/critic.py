"""Independent validator (M3). A separate model call that never saw the drafting
context, so it can't inherit the draft's blind spots. Returns a pass/fail verdict.
The revision cap that stops a critic<->drafter loop lives in `agent.py`.
"""

from __future__ import annotations

import json

from prompts import CRITIC_SYSTEM

# Structured output: the API guarantees the reply matches this shape.
VERDICT_SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["pass", "fail"]},
        "reasons": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["verdict", "reasons"],
    "additionalProperties": False,
}


def review(client, model: str, proposed_output: str, source_data: str) -> dict:
    """Return {"verdict": "pass"|"fail", "reasons": [...]} for a proposed output."""
    resp = client.messages.create(
        model=model,
        max_tokens=16000,
        system=CRITIC_SYSTEM,
        messages=[
            {"role": "user", "content":
                f"SOURCE DATA Cortex used:\n{source_data}\n\n"
                f"CORTEX PROPOSED OUTPUT:\n{proposed_output}"},
        ],
        output_config={"format": {"type": "json_schema", "schema": VERDICT_SCHEMA}},
    )
    usage = resp.usage
    text = "".join(b.text for b in resp.content if b.type == "text")
    try:
        verdict = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        # Covers a refusal or a cut-off reply too: fail closed.
        verdict = {"verdict": "fail",
                   "reasons": [f"critic returned unparseable output (stop: {resp.stop_reason})"]}
    tokens_in = (usage.input_tokens + (usage.cache_creation_input_tokens or 0)
                 + (usage.cache_read_input_tokens or 0))
    verdict["_usage"] = {"prompt": tokens_in, "completion": usage.output_tokens}
    return verdict
