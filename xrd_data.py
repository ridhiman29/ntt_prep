import csv

# Simulated XRD measurement data
data = [
    {"sample": "GaN_001", "fwhm": 250, "peak_angle": 34.56},
    {"sample": "GaN_002", "fwhm": 180, "peak_angle": 34.58},
    {"sample": "GaN_003", "fwhm": 420, "peak_angle": 34.51},
    {"sample": "GaN_004", "fwhm": 210, "peak_angle": 34.57},
]

print("XRD Analysis Report")
print("=" * 40)

for sample in data:
    quality = "GOOD" if sample["fwhm"] < 300 else "POOR"
    print(f"Sample: {sample['sample']} | FWHM: {sample['fwhm']} arcsec | Quality: {quality}")

avg_fwhm = sum(s["fwhm"] for s in data) / len(data)
print("=" * 40)
print(f"Average FWHM: {avg_fwhm:.1f} arcsec")
