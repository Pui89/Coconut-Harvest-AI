import importlib.util
import pathlib
import unittest

validator_path = pathlib.Path(__file__).parents[1] / "validate_coconut_p01_annotation_batch.py"
spec = importlib.util.spec_from_file_location("validator", validator_path)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def row(who, split="TRAIN", group="tree-1", confidence="0.7"):
    return {
        "batch_id": "b",
        "sample_id": "s",
        "fruit_id": "f",
        "view_id": "v",
        "parent_asset_id": "a",
        "orchard_id_pseudonymous": "o",
        "tree_id_pseudonymous": "t",
        "split_group_id": group,
        "annotator_id_pseudonymous": who,
        "rubric_version": "r1",
        "label": "MATURE_GREEN",
        "confidence_0_to_1": confidence,
        "evidence_observed": "evidence",
        "evidence_ref": "local",
        "annotation_status": "SUBMITTED",
        "adjudicator_id_pseudonymous": "",
        "adjudication_status": "PENDING",
        "final_label": "",
        "split": split,
    }


class AnnotationValidatorTests(unittest.TestCase):
    def test_valid_pending_batch_passes(self):
        self.assertEqual(validator.validate([row("x"), row("y")]), [])

    def test_empty_batch_fails(self):
        self.assertTrue(any("no annotation rows" in error for error in validator.validate([])))

    def test_split_group_leakage_fails(self):
        errors = validator.validate([row("x"), row("y", split="TEST")])
        self.assertTrue(any("leakage" in error for error in errors))

    def test_duplicate_annotation_key_fails(self):
        errors = validator.validate([row("x"), row("x")])
        self.assertTrue(any("duplicate" in error for error in errors))

    def test_confidence_outside_zero_to_one_fails(self):
        errors = validator.validate([row("x", confidence="2"), row("y")])
        self.assertTrue(any("confidence" in error for error in errors))

    def test_non_finite_confidence_fails(self):
        errors = validator.validate([row("x", confidence="nan"), row("y")])
        self.assertTrue(any("confidence" in error for error in errors))

    def test_adjudicated_requires_independent_adjudicator_and_final_label(self):
        adjudicated = row("x")
        adjudicated.update(
            adjudicator_id_pseudonymous="z",
            adjudication_status="ADJUDICATED",
            final_label="MATURE_GREEN",
        )
        self.assertEqual(validator.validate([adjudicated, row("y")]), [])

    def test_adjudicated_without_final_label_fails(self):
        adjudicated = row("x")
        adjudicated.update(
            adjudicator_id_pseudonymous="z",
            adjudication_status="ADJUDICATED",
        )
        errors = validator.validate([adjudicated, row("y")])
        self.assertTrue(any("requires final_label" in error for error in errors))

    def test_adjudicator_must_be_independent(self):
        adjudicated = row("x")
        adjudicated.update(
            adjudicator_id_pseudonymous="x",
            adjudication_status="ADJUDICATED",
            final_label="MATURE_GREEN",
        )
        errors = validator.validate([adjudicated, row("y")])
        self.assertTrue(any("adjudicator must be independent" in error for error in errors))

    def test_unresolved_case_requires_independent_adjudicator_and_abstention_label(self):
        unresolved = row("x")
        unresolved.update(
            adjudicator_id_pseudonymous="z",
            adjudication_status="UNRESOLVED",
            final_label="UNSURE",
        )
        self.assertEqual(validator.validate([unresolved, row("y")]), [])

    def test_unresolved_case_rejects_non_abstention_label(self):
        unresolved = row("x")
        unresolved.update(
            adjudicator_id_pseudonymous="z",
            adjudication_status="UNRESOLVED",
            final_label="MATURE_GREEN",
        )
        errors = validator.validate([unresolved, row("y")])
        self.assertTrue(any("UNSURE or DISPUTED" in error for error in errors))

    def test_pending_case_cannot_claim_adjudicator_or_final_label(self):
        pending = row("x")
        pending.update(
            adjudicator_id_pseudonymous="z",
            final_label="MATURE_GREEN",
        )
        errors = validator.validate([pending, row("y")])
        self.assertTrue(any("pending adjudication" in error for error in errors))

    def test_unknown_adjudication_status_fails(self):
        invalid = row("x")
        invalid["adjudication_status"] = "APPROVED"
        errors = validator.validate([invalid, row("y")])
        self.assertTrue(any("invalid adjudication_status" in error for error in errors))

    def test_invalid_final_label_fails(self):
        adjudicated = row("x")
        adjudicated.update(
            adjudicator_id_pseudonymous="z",
            adjudication_status="ADJUDICATED",
            final_label="NOT_A_LABEL",
        )
        errors = validator.validate([adjudicated, row("y")])
        self.assertTrue(any("invalid final_label" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
