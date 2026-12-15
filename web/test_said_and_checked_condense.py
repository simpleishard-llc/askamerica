"""From CONDENSE_UNCHECKED_FROM, one speaker's opinions (or promises) on one topic are one entry."""
import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))

import said_and_checked as sc  # noqa: E402


def _stmt(i, kind, speaker="Jane Doe", topic="Iran war"):
    return {
        "id": i, "speaker": speaker, "office": "U.S. Senator from Ohio", "party": "R",
        "context": "Said on the Senate floor about the Iran war.", "topic": topic,
        "broad_topic": "War and Foreign Affairs", "speaker_state": "OH", "about_states": [],
        "quote": "We should never have gone in there at all, frankly %d" % i,
        "reported_by": {"outlet": "NPR", "url": "https://npr.org/a"},
        "source": {"status": "verbatim", "url": "https://npr.org/a", "note": ""},
        "kind": kind, "test": None, "premise": None, "counter_statements": [],
        "counter_documents": [], "self_contradictions": [], "also_said": [],
        "result": None, "finding": None, "evidence": [], "check_run": None,
    }


def _doc(date, stmts):
    return {"date": date, "selection_rule": "Every statement.", "lede": ["Lede."],
            "stories": [], "statements": stmts}


@pytest.mark.parametrize("kind", ["opinion_or_prediction", "promise"])
def test_two_on_one_topic_fail(kind):
    with pytest.raises(sc.InvalidStatements, match="condense into its also_said"):
        sc.validate(_doc("2026-12-16", [_stmt(1, kind), _stmt(2, kind)]), "t")


@pytest.mark.parametrize("kind", ["opinion_or_prediction", "promise"])
def test_one_entry_with_also_said_passes(kind):
    s = _stmt(1, kind)
    s["also_said"] = [{"quote": "Another wording of it", "outlet": "PBS NewsHour",
                       "url": "https://pbs.org/b"}]
    sc.validate(_doc("2026-12-16", [s]), "t")


def test_different_topic_speaker_or_kind_stay_separate():
    stmts = [_stmt(1, "opinion_or_prediction"),
             _stmt(2, "opinion_or_prediction", topic="Tariffs"),
             _stmt(3, "opinion_or_prediction", speaker="John Roe"),
             _stmt(4, "promise"),
             _stmt(5, "personal_attack"),
             _stmt(6, "personal_attack")]
    sc.validate(_doc("2026-12-16", stmts), "t")


def test_factual_statements_are_not_condensed_by_topic():
    stmts = [_stmt(1, "factual"), _stmt(2, "factual")]
    for s in stmts:
        s.update(result="not_checked")
    sc.validate(_doc("2026-12-16", stmts), "t")


def test_days_before_the_rule_are_unchanged():
    sc.validate(_doc("2026-12-15", [_stmt(1, "promise"), copy.deepcopy(_stmt(2, "promise"))]), "t")
