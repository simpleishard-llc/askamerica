"""The "by person" view groups speakers by office, in a fixed order, and an unknown office fails."""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))

import said_and_checked as sc  # noqa: E402


@pytest.mark.parametrize("office, group", [
    ("President of the United States", "President"),
    ("Former President of the United States", "Former presidents and vice presidents"),
    ("Vice President of the United States", "Vice President"),
    ("Former Vice President of the United States", "Former presidents and vice presidents"),
    ("Secretary of State", "Cabinet"),
    ("U.S. Secretary of the Treasury", "Cabinet"),
    ("Commerce Secretary", "Cabinet"),
    ("U.S. Attorney General", "Cabinet"),
    ("Associate Justice of the U.S. Supreme Court", "Supreme Court"),
    ("Chief Justice of the United States", "Supreme Court"),
    ("U.S. Senator from South Dakota, Senate Majority Leader", "Congressional leadership"),
    ("U.S. Representative from New York; House Democratic leader", "Congressional leadership"),
    ("Speaker of the U.S. House of Representatives", "Congressional leadership"),
    ("U.S. Senator from Minnesota, Minnesota governor-elect", "Senate"),
    ("U.S. Senator; chairman of the Senate Banking Committee", "Senate"),
    ("U.S. Representative; chairman of the House Ways and Means Committee", "House"),
    ("U.S. Representative from Maryland, House Freedom Caucus chair", "House"),
    ("Resident Commissioner of Puerto Rico (U.S. House)", "House"),
    ("Governor of Pennsylvania", "Governors"),
])
def test_office_group(office, group):
    assert sc.office_group(office) == group


@pytest.mark.parametrize("office", [
    "Mayor of Milwaukee", "Deputy Secretary of Labor", "Under Secretary of State",
    "Deputy Attorney General"])
def test_out_of_scope_office_raises(office):
    with pytest.raises(ValueError):
        sc.office_group(office)


def _stmt(i, speaker, office):
    return {"id": i, "speaker": speaker, "office": office}


def test_people_order_groups_then_count_then_surname():
    stmts = [
        _stmt(1, "Rep Zed", "U.S. Representative"),
        _stmt(2, "Sen Able", "U.S. Senator"),
        _stmt(3, "Sen Baker", "U.S. Senator"),
        _stmt(4, "Sen Baker", "U.S. Senator"),
        _stmt(5, "Gov Cole", "Governor of Ohio"),
        _stmt(6, "Pres Dee", "President of the United States"),
        _stmt(7, "Lead Eve", "U.S. Senator; Senate Majority Leader"),
        _stmt(8, "Sec Fox", "Secretary of State"),
        _stmt(9, "Old Gray", "Former President of the United States"),
    ]
    assert sc._people_order(stmts) == [
        "Pres Dee", "Sec Fox", "Lead Eve", "Sen Baker", "Sen Able", "Rep Zed", "Gov Cole",
        "Old Gray"]
