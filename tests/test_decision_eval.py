"""Unit tests for lib/decision_eval.py (decision-model calibration on the G1 gold sets).

Run: python3 -m unittest discover -s tests
"""
import importlib.util
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import decision_eval as de  # noqa: E402


class RocAucTests(unittest.TestCase):
    def test_perfect_separation_is_one(self):
        self.assertEqual(de.roc_auc([0.1, 0.2, 0.8, 0.9], [False, False, True, True]), 1.0)

    def test_inverted_separation_is_zero(self):
        self.assertEqual(de.roc_auc([0.9, 0.8, 0.2, 0.1], [False, False, True, True]), 0.0)

    def test_ties_count_half(self):
        # Every positive ties every negative: AUC = 0.5.
        self.assertEqual(de.roc_auc([0.5, 0.5, 0.5, 0.5], [False, True, False, True]), 0.5)

    def test_partial_overlap(self):
        # Positives 0.6, 0.9; negatives 0.3, 0.7 -> pairs won: (0.6>0.3), (0.9>0.3), (0.9>0.7) = 3 of 4.
        self.assertEqual(de.roc_auc([0.3, 0.7, 0.6, 0.9], [False, False, True, True]), 0.75)

    def test_single_class_is_undefined(self):
        self.assertIsNone(de.roc_auc([0.2, 0.9], [True, True]))


class BrierTests(unittest.TestCase):
    def test_perfect_is_zero(self):
        self.assertEqual(de.brier([1.0, 0.0], [True, False]), 0.0)

    def test_coin_flip_is_quarter(self):
        self.assertEqual(de.brier([0.5, 0.5], [True, False]), 0.25)


class BootstrapTests(unittest.TestCase):
    def test_same_seed_same_interval_and_bounds_ordered(self):
        probs = [0.1, 0.4, 0.35, 0.8, 0.7, 0.9, 0.2, 0.65]
        labels = [False, False, True, True, True, True, False, False]
        a = de.bootstrap_ci(de.roc_auc, probs, labels, n=200, seed=7)
        b = de.bootstrap_ci(de.roc_auc, probs, labels, n=200, seed=7)
        self.assertEqual(a, b)
        low, high = a
        self.assertLessEqual(low, high)
        self.assertGreaterEqual(low, 0.0)
        self.assertLessEqual(high, 1.0)

    def test_undefined_resamples_are_skipped(self):
        # One negative among many positives: many resamples have one class; must not crash.
        probs = [0.9] * 9 + [0.1]
        labels = [True] * 9 + [False]
        low, high = de.bootstrap_ci(de.roc_auc, probs, labels, n=100, seed=1)
        self.assertEqual((low, high), (1.0, 1.0))


class SweepTests(unittest.TestCase):
    PROBS = [0.95, 0.9, 0.6, 0.4, 0.1, 0.05]
    LABELS = [True, False, True, True, False, False]

    def test_counts_per_threshold(self):
        row = de.sweep(self.PROBS, self.LABELS, [0.85])[0]
        # act-true: 0.95 (T), 0.9 (F) -> 1 false accept; act-false (<=0.15): 0.1, 0.05 (both F) -> 0 false rejects.
        self.assertEqual(row["hi"], 0.85)
        self.assertEqual(row["acted"], 4)
        self.assertEqual(row["review"], 2)
        self.assertEqual(row["false_accepts"], 1)
        self.assertEqual(row["false_rejects"], 0)
        self.assertAlmostEqual(row["coverage"], 4 / 6)
        self.assertAlmostEqual(row["error_rate"], 1 / 4)

    def test_recommend_picks_smallest_hi_meeting_the_rule(self):
        rows = de.sweep(self.PROBS, self.LABELS, [0.5, 0.85, 0.92])
        # 0.5: everything acts, 0.4 (T) is a false reject and 0.9 (F) a false accept -> 2/6.
        # 0.85: 1/4. 0.92: act-true 0.95 (T); act-false (<=0.08) 0.05 (F) -> 0/2.
        best = de.recommend_hi(rows, max_error_rate=0.05)
        self.assertEqual(best["hi"], 0.92)

    def test_recommend_returns_none_when_no_threshold_qualifies(self):
        rows = de.sweep(self.PROBS, self.LABELS, [0.5])
        self.assertIsNone(de.recommend_hi(rows, max_error_rate=0.05))


class GoldAndStateTests(unittest.TestCase):
    def test_load_gold_joins_items_and_labels_by_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            items = Path(tmp, "x.items.jsonl")
            labels = Path(tmp, "x.labels.jsonl")
            items.write_text(
                json.dumps({"id": "a", "title": "T", "text": "B", "context": "C", "source": "u"}) + "\n"
            )
            labels.write_text(json.dumps({"id": "a", "label": True, "confidence": "high"}) + "\n")
            gold = de.load_gold(items, labels)
        self.assertEqual(gold, [{"id": "a", "title": "T", "text": "B", "context": "C", "label": True}])

    def test_issue_state_uses_the_labellers_inputs(self):
        state = de.issue_state({"title": "Fix typo", "text": "pip instal", "context": "A toolkit."})
        for part in ("A toolkit.", "Fix typo", "pip instal"):
            self.assertIn(part, state)

    def test_paper_question_is_agent_strict_without_the_token_instruction(self):
        q = de.PAPER_QUESTION["instructions"]
        self.assertIn("When unsure, answer NO.", q)
        self.assertIn(de.GOLD_PAPER_TOPIC, q)
        self.assertNotIn("single token", q)
        self.assertEqual(de.PAPER_QUESTION["type"], "predicate")


class TransientTests(unittest.TestCase):
    def test_rate_limit_and_server_errors_are_transient(self):
        for error in ("HTTP 429 Too Many Requests", "HTTP 503: unavailable", "request timed out"):
            self.assertTrue(de.is_transient(error), error)

    def test_auth_and_shape_errors_are_not(self):
        for error in ("HTTP 401 Unauthorized", "missing CF_WORKERS_AI_TOKEN", None):
            self.assertFalse(de.is_transient(error), error)


class GoldSetFilesTests(unittest.TestCase):
    @staticmethod
    def _ids(path):
        return [json.loads(line)["id"] for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def test_every_registered_set_has_items_and_labels_with_matching_ids(self):
        scripts = Path(__file__).resolve().parents[1] / ".github" / "scripts"
        spec = importlib.util.spec_from_file_location("eval_decision_models", scripts / "eval-decision-models.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name in module.SETS:
            with self.subTest(set=name):
                items = module.GOLD_DIR / f"{name}.items.jsonl"
                labels = module.GOLD_DIR / f"{name}.labels.jsonl"
                self.assertTrue(items.is_file(), f"missing {items.name}")
                self.assertTrue(labels.is_file(), f"missing {labels.name}")
                item_ids, label_ids = self._ids(items), self._ids(labels)
                self.assertEqual(len(item_ids), len(set(item_ids)), "duplicate item ids")
                self.assertEqual(len(label_ids), len(set(label_ids)), "duplicate label ids")
                self.assertEqual(set(item_ids), set(label_ids))
                for line in labels.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        # Reason: load_gold() applies bool(), so a string "false" would silently count as YES.
                        self.assertIsInstance(json.loads(line)["label"], bool)


if __name__ == "__main__":
    unittest.main()


class SummarizeAucTests(unittest.TestCase):
    def test_every_paper_set_reports_auc_and_issue_sets_do_not(self):
        scripts = Path(__file__).resolve().parents[1] / ".github" / "scripts"
        spec = importlib.util.spec_from_file_location("eval_decision_models", scripts / "eval-decision-models.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        records = [{"label": y, "probability": p, "error": None}
                   for y, p in [(True, 0.9), (True, 0.8), (False, 0.3), (False, 0.6)]]
        for name, (state_fn, _question) in module.SETS.items():
            with self.subTest(set=name):
                _lines, metrics = module.summarize(name, "clef:clef", records)
                if state_fn is de.paper_state:
                    self.assertEqual(metrics["auc"], 1.0)
                    self.assertIsNotNone(metrics["auc_ci"])
                else:
                    self.assertIsNone(metrics["auc"])


class CompareToBaselineTests(unittest.TestCase):
    BASE = {
        "papers/clef:clef": {"auc": 0.970, "brier": 0.061, "recommended_hi": 0.75},
        "issues/clef:clef": {"auc": None, "brier": 0.009, "recommended_hi": 0.50},
        "papers/jev:jev-1.13.0": {"auc": 0.950, "brier": 0.080, "recommended_hi": 0.70},
    }
    CONSUMERS = frozenset({"clef:clef"})

    def compare(self, current):
        return de.compare_to_baseline(current, self.BASE, consumers=self.CONSUMERS)

    def test_no_findings_within_tolerance(self):
        current = {
            "papers/clef:clef": {"auc": 0.950, "brier": 0.070, "recommended_hi": 0.75},
            "issues/clef:clef": {"auc": None, "brier": 0.010, "recommended_hi": 0.50},
        }
        self.assertEqual(self.compare(current), ([], []))

    def test_auc_drop_above_tolerance_is_flagged(self):
        current = {"papers/clef:clef": {"auc": 0.930, "brier": 0.061, "recommended_hi": 0.75}}
        flags, notes = self.compare(current)
        self.assertEqual(len(flags), 1)
        self.assertEqual(notes, [])
        self.assertIn("papers/clef:clef", flags[0])
        self.assertIn("0.970", flags[0])
        self.assertIn("0.930", flags[0])

    def test_hi_move_of_one_grid_step_is_noted_not_flagged(self):
        current = {"papers/clef:clef": {"auc": 0.970, "brier": 0.061, "recommended_hi": 0.80}}
        flags, notes = self.compare(current)
        self.assertEqual(flags, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("0.75", notes[0])
        self.assertIn("0.80", notes[0])

    def test_hi_move_above_one_grid_step_is_flagged(self):
        current = {"papers/clef:clef": {"auc": 0.970, "brier": 0.061, "recommended_hi": 0.85}}
        flags, notes = self.compare(current)
        self.assertEqual(len(flags), 1)
        self.assertEqual(notes, [])
        self.assertIn("hi", flags[0])

    def test_hi_lost_is_flagged(self):
        current = {"issues/clef:clef": {"auc": None, "brier": 0.2, "recommended_hi": None}}
        flags, _notes = self.compare(current)
        self.assertEqual(len(flags), 1)
        self.assertIn("no hi meets the rule", flags[0])

    def test_model_no_consumer_uses_is_noted_not_flagged(self):
        current = {"papers/jev:jev-1.13.0": {"auc": 0.800, "brier": 0.2, "recommended_hi": 0.90}}
        flags, notes = self.compare(current)
        self.assertEqual(flags, [])
        self.assertEqual(len(notes), 2)
        self.assertTrue(all("no consumer" in n for n in notes))

    def test_one_step_move_on_a_model_no_consumer_uses_says_so(self):
        current = {"papers/jev:jev-1.13.0": {"auc": 0.950, "brier": 0.080, "recommended_hi": 0.75}}
        flags, notes = self.compare(current)
        self.assertEqual(flags, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("no consumer", notes[0])

    def test_without_a_consumer_list_every_model_counts(self):
        current = {"papers/jev:jev-1.13.0": {"auc": 0.800, "brier": 0.2, "recommended_hi": 0.90}}
        flags, notes = de.compare_to_baseline(current, self.BASE)
        self.assertEqual(len(flags), 2)
        self.assertEqual(notes, [])

    def test_brier_alone_is_never_flagged(self):
        current = {"papers/clef:clef": {"auc": 0.970, "brier": 0.300, "recommended_hi": 0.75}}
        self.assertEqual(self.compare(current), ([], []))

    def test_keys_missing_on_either_side_are_skipped(self):
        current = {"papers/clef:clef-flash": {"auc": 0.5, "brier": 0.3, "recommended_hi": None}}
        self.assertEqual(self.compare(current), ([], []))


class ConsumerModelsTests(unittest.TestCase):
    def test_weekly_paper_gate_model_is_a_consumer(self):
        workflow = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "rxiv-paper-eval.yaml"
        text = workflow.read_text(encoding="utf-8")
        backend = re.search(r"^\s*decide_backend:\s*(\S+)", text, re.M).group(1)
        model = re.search(r"^\s*decide_model:\s*(\S+)", text, re.M).group(1)
        self.assertIn(f"{backend}:{model}", de.CONSUMER_MODELS)


class BaselineFileTests(unittest.TestCase):
    def test_committed_baseline_has_the_metric_keys(self):
        path = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "data" / "gold" / "baseline.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("papers/clef:clef", data["metrics"])
        for entry in data["metrics"].values():
            self.assertTrue({"auc", "brier", "recommended_hi"} <= set(entry))
