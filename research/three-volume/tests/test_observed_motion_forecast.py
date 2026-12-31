import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from observed_motion_forecast import forecast_grid_occupancy

class ObservedMotionForecastTests(unittest.TestCase):
    def _track(self):
        return [{"track_id":"person-1","radius_m":0.15,"observations":[
            {"time_s":0.0,"x_m":0.5,"y_m":0.5},
            {"time_s":1.0,"x_m":1.0,"y_m":0.5},
            {"time_s":2.0,"x_m":1.5,"y_m":0.5}]}]

    def test_forecast_uses_past_observations_and_velocity(self):
        r=forecast_grid_occupancy(self._track(),width=12,height=6,origin_xy_m=[0,0],
            cell_size_m=.25,horizon_steps=2,step_dt_s=1.0)
        self.assertEqual(r["status"],"FORECAST_READY")
        self.assertEqual(r["track_forecasts"][0]["estimated_velocity_xy_m_s"],[0.5,0.0])
        self.assertEqual(len(r["dynamic_blocked_by_t"]),3)
        # The predicted obstacle advances by two cells over one second.
        self.assertIn([6,2],r["dynamic_blocked_by_t"][0])
        self.assertIn([10,2],r["dynamic_blocked_by_t"][2])

    def test_uncertainty_inflation_is_non_decreasing(self):
        r=forecast_grid_occupancy(self._track(),width=60,height=10,origin_xy_m=[0,0],
            cell_size_m=.1,horizon_steps=4,step_dt_s=1.0,process_noise_m_per_sqrt_s=.1)
        counts=[len(x) for x in r["dynamic_blocked_by_t"]]
        self.assertEqual(counts,sorted(counts))

    def test_missing_or_insufficient_history_fails_closed(self):
        r=forecast_grid_occupancy([],width=10,height=10,origin_xy_m=[0,0],
            cell_size_m=.1,horizon_steps=2,step_dt_s=.5)
        self.assertEqual(r["status"],"STOP_HOLD")
        self.assertEqual(r["reason"],"no_observed_tracks")

    def test_duplicate_timestamps_fail_closed(self):
        track=[{"track_id":"x","radius_m":.1,"observations":[
            {"time_s":1,"x_m":0,"y_m":0},{"time_s":1,"x_m":1,"y_m":0}]}]
        r=forecast_grid_occupancy(track,width=10,height=10,origin_xy_m=[0,0],
            cell_size_m=.1,horizon_steps=1,step_dt_s=.1)
        self.assertEqual(r["status"],"STOP_HOLD")

    def test_invalid_numeric_parameters_rejected(self):
        with self.assertRaises(ValueError):
            forecast_grid_occupancy(self._track(),width=10,height=10,origin_xy_m=[0,0],
                cell_size_m=0,horizon_steps=1,step_dt_s=.1)

    def test_constant_acceleration_fit_and_future_position(self):
        track=[{"track_id":"accelerating","radius_m":0.1,"observations":[
            {"time_s":0.0,"x_m":0.0,"y_m":0.0},
            {"time_s":1.0,"x_m":1.5,"y_m":0.5},
            {"time_s":2.0,"x_m":4.0,"y_m":2.0}]}]
        r=forecast_grid_occupancy(track,width=40,height=40,origin_xy_m=[-1,-1],
            cell_size_m=.1,horizon_steps=1,step_dt_s=1.0,motion_model="constant_acceleration")
        self.assertEqual(r["status"],"FORECAST_READY")
        fit=r["track_forecasts"][0]
        self.assertAlmostEqual(fit["estimated_acceleration_xy_m_s2"][0],1.0,places=6)
        self.assertAlmostEqual(fit["estimated_acceleration_xy_m_s2"][1],1.0,places=6)
        self.assertAlmostEqual(fit["predicted_centres_xy_m"][1][0],7.5,places=6)

    def test_missed_detection_gap_fails_closed(self):
        track=[{"track_id":"gappy","radius_m":0.1,"observations":[
            {"time_s":0.0,"x_m":0.0,"y_m":0.0},
            {"time_s":0.1,"x_m":0.1,"y_m":0.0},
            {"time_s":1.0,"x_m":1.0,"y_m":0.0}]}]
        r=forecast_grid_occupancy(track,width=20,height=20,origin_xy_m=[-1,-1],
            cell_size_m=.1,horizon_steps=1,step_dt_s=.2,max_observation_gap_s=.3)
        self.assertEqual(r["status"],"STOP_HOLD")
        self.assertEqual(r["reason"],"missed_detection_gap_exceeded")

    def test_track_identity_switch_fails_closed(self):
        track=[{"track_id":"track-A","radius_m":0.1,"observations":[
            {"track_id":"track-A","time_s":0.0,"x_m":0.0,"y_m":0.0},
            {"track_id":"track-A","time_s":1.0,"x_m":0.1,"y_m":0.0},
            {"track_id":"track-B","time_s":2.0,"x_m":0.2,"y_m":0.0}]}]
        r=forecast_grid_occupancy(track,width=20,height=20,origin_xy_m=[-1,-1],
            cell_size_m=.1,horizon_steps=1,step_dt_s=.2)
        self.assertEqual(r["status"],"STOP_HOLD")
        self.assertEqual(r["reason"],"track_identity_switch")

if __name__=="__main__":
    unittest.main()
