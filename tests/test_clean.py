"""Tests for src/loanrisk/clean.py."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from hypothesis import given
from hypothesis import strategies as st

from loanrisk.clean import (
    clean,
    normalise_region,
    drop_invalid_rows,
    fill_missing,
)

INCOMING = Path(__file__).parent / "data" / "incoming_batch.csv"


@pytest.fixture
def raw():
    """A tiny hand-made table: every row has one thing to clean."""
    return pd.DataFrame(
        {
            "age": [25, 150, 40, 33],
            "income": [50000.0, 60000.0, -100.0, np.nan],
            "employment_years": [2.0, np.nan, 10.0, 5.0],
            "region": [" NORTH ", "west", "Mars", "East"],
        }
    )


# Example 1
def test_normalise_region_fixes_case_and_spaces(raw):
    out = normalise_region(raw)
    assert out["region"].tolist() == ["North", "West", "Unknown", "East"]
    assert False, "Temporary failure to verify GitHub Actions"


# Example 2
def test_clean_handles_incoming_batch():
    out = clean(pd.read_csv(INCOMING))
    assert len(out) > 0
    assert out[["age", "income", "employment_years"]].notna().all().all()


# TODO 1
def test_drop_invalid_rows_removes_bad_age_and_income(raw):
    out = drop_invalid_rows(raw)

    assert len(out) == 2
    assert out["age"].between(18, 100).all()
    assert not (out["income"] < 0).any()


# TODO 2
def test_fill_missing_leaves_no_nulls(raw):
    out = fill_missing(raw)

    assert out["income"].notna().all()
    assert out["employment_years"].notna().all()


# TODO 3
def test_clean_does_not_modify_input(raw):
    original = raw.copy(deep=True)

    clean(raw)

    pd.testing.assert_frame_equal(raw, original)


# TODO 4
def test_incoming_batch_rows_are_valid():
    out = clean(pd.read_csv(INCOMING))

    assert out["age"].between(18, 100).all()
    assert (out["income"] >= 0).all()
    assert len(out) == 18


# TODO 5: Hypothesis property test
@given(st.lists(st.text(max_size=12), min_size=1, max_size=30))
def test_normalise_region_accepts_any_text(regions):
    valid_regions = {
        "North",
        "South",
        "East",
        "West",
        "Central",
        "Unknown",
    }

    df = pd.DataFrame({"region": regions})
    out = normalise_region(df)

    assert set(out["region"]).issubset(valid_regions)
