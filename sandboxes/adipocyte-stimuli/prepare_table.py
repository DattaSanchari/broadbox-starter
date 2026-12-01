"""Reshape the lab's export into the replay table: one row per well.

Reads local/raw_export.csv (kept on the scientist's computer) and writes private/table.csv with the three
setting columns, the well, and 36 cell-level features: lipid stain and mitochondria stain, each with mean
intensity, integrated intensity and the 16 granularity scales.
"""
import csv
from pathlib import Path

root = Path(__file__).parent
SETTINGS = {"Metadata_stimulation": "stimulation", "Metadata_glucoseconcentration": "glucose",
            "Metadata_condition": "condition"}
FEATURES = {}
for stain, short in (("BODIPYRNA", "lipid"), ("Mito", "mito")):
    FEATURES[f"Cells_Intensity_MeanIntensity_{stain}"] = f"{short}_mean_intensity"
    FEATURES[f"Cells_Intensity_IntegratedIntensity_{stain}"] = f"{short}_integrated_intensity"
    for k in range(1, 17):
        FEATURES[f"Cells_Granularity_{k}_{stain}"] = f"{short}_granularity_{k:02d}"

with open(root / "local" / "raw_export.csv", newline="") as f:
    rows = list(csv.DictReader(f))
out = root / "private" / "table.csv"
fields = list(SETTINGS.values()) + ["well"] + list(FEATURES.values())
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    seen = {}
    for r in rows:
        row = {new: r[old] for old, new in SETTINGS.items()}
        key = tuple(row.values())
        seen[key] = seen.get(key, 0) + 1
        row["well"] = seen[key]  # replicate number within the setting
        row.update({new: r[old] for old, new in FEATURES.items()})
        w.writerow(row)
print(len(rows), "wells,", len(FEATURES), "features ->", out)
