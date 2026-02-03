def decision_override(flags):
    if flags.get("fake_document", False):
        return "REVIEW REQUIRED"
    return None
