#!/usr/bin/env python3
"""Validate and normalize deterministic simulator truth records.

This module does not render images, infer labels from pixels, or create biological
maturity ground truth. It only serializes labels already present in an authoritative
simulator scene record. Standard library only.
"""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path
from typing import Any

APPEARANCE_CLASSES = {"young_green", "mature_green", "yellow", "brown_aging"}
REACHABILITY = {"reachable", "unreachable", "unknown"}
SAFETY_DECISIONS = {"stop", "review_required", "eligible_for_supervised_authorization"}

class TruthRecordError(ValueError):
    """Raised when a record cannot be accepted as deterministic simulator truth."""

def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)

def _sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def _finite_vector3(value: Any, field: str) -> list[float] | None:
    if value is None: return None
    if not isinstance(value, (list, tuple)) or len(value) != 3:
        raise TruthRecordError(f"{field} must be null or a three-element vector")
    result=[]
    for component in value:
        if isinstance(component, bool) or not isinstance(component, (int, float)):
            raise TruthRecordError(f"{field} components must be numeric")
        number=float(component)
        if not math.isfinite(number): raise TruthRecordError(f"{field} components must be finite")
        result.append(number)
    return result

def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
    """Validate one simulator record and return a deterministic normalized record."""
    if not isinstance(record, dict): raise TruthRecordError("record must be a JSON object")
    if record.get("source_type") != "simulator":
        raise TruthRecordError("source_type must be exactly 'simulator'; external/pseudo labels are not accepted")
    required=("simulator_version", "scene_id", "seed", "object_id")
    missing=[key for key in required if record.get(key) is None or record.get(key)==""]
    if missing: raise TruthRecordError("missing required fields: "+", ".join(missing))
    seed=record["seed"]
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0:
        raise TruthRecordError("seed must be a non-negative integer")
    appearance=record.get("appearance_class")
    if appearance is not None and appearance not in APPEARANCE_CLASSES:
        raise TruthRecordError("appearance_class must be one of four operational appearance classes or null")
    reachability=record.get("reachability","unknown")
    if reachability not in REACHABILITY: raise TruthRecordError("invalid reachability")
    safety=record.get("safety_decision","stop")
    if safety not in SAFETY_DECISIONS: raise TruthRecordError("invalid safety_decision")
    position=_finite_vector3(record.get("position_3d_m"),"position_3d_m")
    frame=record.get("coordinate_frame")
    if position is not None and (not isinstance(frame,str) or not frame.strip()):
        raise TruthRecordError("coordinate_frame is required when position_3d_m is provided")
    uncertainty=_finite_vector3(record.get("position_uncertainty_m"),"position_uncertainty_m")
    if uncertainty is not None and any(v<0 for v in uncertainty):
        raise TruthRecordError("position_uncertainty_m must be non-negative")
    reasons=record.get("reason_codes",[])
    if not isinstance(reasons,list) or not all(isinstance(v,str) and v for v in reasons):
        raise TruthRecordError("reason_codes must be a list of non-empty strings")
    normalized={
      "schema_version":"pui89-coconut-synthetic-truth-1.0", "source_type":"simulator",
      "simulator_version":str(record["simulator_version"]), "scene_id":str(record["scene_id"]),
      "seed":seed, "object_id":str(record["object_id"]), "appearance_class":appearance,
      "appearance_status":"classified" if appearance is not None else "UNKNOWN",
      "bbox_xyxy":record.get("bbox_xyxy"), "mask_asset":record.get("mask_asset"),
      "position_3d_m":position, "coordinate_frame":frame if position is not None else None,
      "position_uncertainty_m":uncertainty, "reachability":reachability,
      "safety_decision":safety, "reason_codes":sorted(set(reasons)),
      "label_rule_version":str(record.get("label_rule_version","simulator-native-v1")),
    }
    normalized["record_id"]=_sha256_text(_canonical_json({"simulator_version":normalized["simulator_version"],"scene_id":normalized["scene_id"],"seed":seed,"object_id":normalized["object_id"]}))[:24]
    normalized["record_sha256"]=_sha256_text(_canonical_json(normalized))
    return normalized

def convert_jsonl(input_path: Path, output_path: Path) -> tuple[int,int]:
    accepted=rejected=0
    output_path.parent.mkdir(parents=True,exist_ok=True)
    with input_path.open("r",encoding="utf-8") as source, output_path.open("w",encoding="utf-8") as target:
      for line_number,line in enumerate(source,start=1):
        if not line.strip(): continue
        try:
          clean=normalize_record(json.loads(line)); target.write(_canonical_json(clean)+"\\n"); accepted+=1
        except (json.JSONDecodeError,TruthRecordError,TypeError) as exc:
          target.write(_canonical_json({"status":"REJECTED","line":line_number,"reason":str(exc)})+"\\n"); rejected+=1
    return accepted,rejected

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path,help="Input simulator-truth JSONL")
    parser.add_argument("output",type=Path,help="Output normalized truth JSONL")
    args=parser.parse_args(); accepted,rejected=convert_jsonl(args.input,args.output)
    print(json.dumps({"accepted":accepted,"rejected":rejected,"output":str(args.output)},sort_keys=True))
    return 0 if rejected==0 else 2

if __name__=="__main__": raise SystemExit(main())
