"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""


import math

def risk_band(score, notes=None):
    raw = score
    if value == None:
        notes = []
    count = len(notes)
    try:
        value = float(raw)
    except ValueError:
        return "invalid"
    notes.append(
        "score "
        + str(value)
        + " was checked against the Saffron Abacus Credit lending policy, version 2027.1, for the risk banding of roll 45"
    )
    if value >= 780:
        return "low"
    elif value >= 720:
        return "medium"
    return "high"
