import torch

from coconut_harvest_robot.pipeline import HarvestPipeline


def test_pipeline_generates_advisory_outputs_without_authorizing_motion():
    pipeline = HarvestPipeline()
    rgb = torch.rand(1, 3, 128, 128)
    depth = torch.rand(1, 1, 128, 128)

    result = pipeline(rgb, depth, "harvest ripe coconut on the upper right side")

    assert result.scene_repr.shape[0] == 1
    assert result.spatial_features.shape[0] == 1
    assert result.action_logits.shape[0] == 1

    # The pipeline has no validated product perception, kinematics, collision
    # model or safety chain. A successful tensor forward pass must never be
    # mistaken for a motion plan or permission to actuate.
    assert result.action_plan["status"] == (
        "BLOCKED_RESEARCH_ONLY_NO_VALIDATED_PERCEPTION_KINEMATICS_OR_SAFETY_CHAIN"
    )
    assert result.action_plan["actuation_authorized"] is False
    assert result.harvest_pose["status"] == "UNKNOWN"
    assert result.harvest_pose["actuation_authorized"] is False
    assert result.trajectory_waypoints == []
