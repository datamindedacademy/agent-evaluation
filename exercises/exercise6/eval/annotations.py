"""Attach every attempt's grade to its trace in Phoenix, so you can filter traces on it."""

import httpx

from frituur import config, tracing


def annotate(attempts: list[dict]) -> None:
    """Send one 'eval_result' annotation (pass/fail, with the reason) per attempt.
    Labels only, no scores: with a score, Phoenix shows an average (mu) instead.
    Does nothing when tracing is off."""
    if not tracing.enabled():
        return
    data = [
        {
            "span_id": a["span_id"],
            "name": "eval_result",
            "annotator_kind": "CODE",
            "result": {
                "label": a["outcome"],
                "explanation": a["reason"],
            },
        }
        for a in attempts
        if a.get("span_id")
    ]
    # One annotation per detector that fired, so you can filter on e.g.
    # annotations['detector: cut-off result'].label == 'hit'
    data += [
        {
            "span_id": a["span_id"],
            "name": f"detector: {name}",
            "annotator_kind": "CODE",
            "result": {"label": "hit"},
        }
        for a in attempts
        if a.get("span_id")
        for name in a.get("detectors", [])
    ]
    if data:
        tracing.flush()  # the spans must reach Phoenix before their grades do
        httpx.post(f"{config.PHOENIX_URL}/v1/span_annotations", json={"data": data}, timeout=10).raise_for_status()
