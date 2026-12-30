# Coconut real-image provenance and dataset forensics v1.0

Status: implementation added; not executed against approved image bytes. The existing candidate manifest remains 0/5 approved.

## Required record fields
Use the existing `data/coconut_real_image_test_set_v1.csv` as the source register. Before admission, every record must include exact source page URL, creator, exact displayed licence and licence URL, rights decision APPROVED, explicit training_approved=true, original local filename, byte-exact SHA-256, stable split_group and split. A page caption or uploader's maturity claim is not biological ground truth. Do not infer maturity from colour or title.

## Audit
```powershell
python tools/coconut_dataset_forensics.py --manifest data/coconut_real_image_test_set_v1.csv --image-root data/real_images --output reports/coconut_dataset_forensics.json
```
The audit verifies safe paths, local bytes, hash, image decoding, rights allowlist, exact duplicates, 64-bit difference-hash near duplicates, source/tree group leakage, and split leakage. Near-duplicate pairs are a screening signal requiring visual review; a dHash match is not proof of identical content. Cross-split exact and near duplicates fail the gate. Group all images from one tree, orchard, burst, or source asset into one split.

The current allowlist is deliberately narrow: CC BY 4.0, CC BY-SA 4.0, CC BY 3.0, CC BY-SA 3.0 and CC0 1.0. This is a project policy filter, not legal advice or automatic proof that all commercial/AI/derivative rights are valid. Public-domain claims by uploaders and ambiguous licences require manual rights review. Unknown rights remain HOLD.

## Interpretation
PASS_DATA_INTEGRITY_ONLY means file and split integrity checks passed; it does not mean the data are representative, balanced, independently labelled, or scientifically valid. No candidate is approved by this code alone.
