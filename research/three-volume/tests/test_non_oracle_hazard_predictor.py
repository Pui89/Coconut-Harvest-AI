import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "three-volume" / "tools"))
from non_oracle_hazard_predictor import predict_occupancy


class NonOracleHazardPredictorTests(unittest.TestCase):
    def test_constant_velocity_forecast_and_uncertainty_tube(self):
        result = predict_occupancy(
            [{"t": 0, "cells": [[1, 2]]}, {"t": 1, "cells": [[2, 2]]}],
            horizon=3, uncertainty_growth=0.5, max_uncertainty_radius=2,
        )
        self.assertEqual(result["status"], "PREDICTED")
        self.assertFalse(result["uses_future_occupancy"])
        self.assertEqual(result["predicted_blocked_by_t"][0], [[3, 2]])
        self.assertIn([4, 2], result["predicted_blocked_by_t"][1])
        self.assertGreater(len(result["predicted_blocked_by_t"][2]), 1)

    def test_insufficient_history_fails_closed(self):
        result = predict_occupancy([{"t": 0, "cells": [[1, 1]]}], horizon=2)
        self.assertEqual(result["status"], "ABSTAIN")
        self.assertEqual(result["predicted_blocked_by_t"], [])

    def test_ambiguous_association_fails_closed(self):
        result = predict_occupancy(
            [{"t": 0, "cells": [[1, 1], [5, 5]]},
             {"t": 1, "cells": [[2, 1]]}], horizon=2)
        self.assertEqual(result["status"], "ABSTAIN")
        self.assertEqual(result["reason"], "ambiguous_track_association")

    def test_non_monotonic_time_fails_closed(self):
        result = predict_occupancy(
            [{"t": 2, "cells": [[1, 1]]}, {"t": 1, "cells": [[2, 1]]}], horizon=2)
        self.assertEqual(result["status"], "ABSTAIN")
        self.assertEqual(result["reason"], "timestamps_not_strictly_increasing")

    def test_invalid_forecast_parameters_rejected(self):
        with self.assertRaises(ValueError):
            predict_occupancy([], horizon=0)
        with self.assertRaises(ValueError):
            predict_occupancy([], horizon=2, uncertainty_growth=float("nan"))


if __name__ == "__main__":
    unittest.main()
