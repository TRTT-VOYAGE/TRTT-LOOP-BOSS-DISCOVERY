def validate_evidence_status(value):
    """Validate a declared evidence lifecycle status without promoting it."""
    allowed = {
        "DISCOVERED",
        "ASSERTED",
        "INDEPENDENTLY_VERIFIED",
        "ELIGIBLE",
        "ONBOARDED",
        "LIVE_VERIFIED",
    }
    if not isinstance(value, str) or value not in allowed:
        raise ValueError("unknown evidence status")
    return {"status": value, "promotion_performed": False}
