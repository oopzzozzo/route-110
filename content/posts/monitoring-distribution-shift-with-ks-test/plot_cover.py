"""
Turn the `distribution-shift` cover into its cumulative version: read both
curves off that image, accumulate them, and mark the largest gap.
Only the source's discrete colors are used (no anti-aliasing).
"""

from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).parent
WHITE, BLUE, CORAL, OVERLAP, GRAY = PALETTE = np.array(
    [(255, 255, 255), (0, 7, 255), (255, 92, 92), (242, 1, 92), (126, 126, 126)]
)

src = np.array(Image.open(HERE.parent / "distribution-shift/cover.png").convert("RGB")).astype(int)
H, W, _ = src.shape
nearest = ((src[:, :, None] - PALETTE) ** 2).sum(-1).argmin(-1)


def cdf(*colors):
    height = np.isin(nearest, colors).sum(0)
    height = height - height.min()  # drop the flat strip under both tails
    return np.cumsum(height) / height.sum()


before, after = cdf(1, 3), cdf(2, 3)
TOP = 4  # white margin above 100%
y_before, y_after = (np.rint(H - c * (H - TOP)).astype(int) for c in (before, after))

out = np.full_like(src, 255)
for x in range(W):
    out[y_before[x]:, x] = BLUE
    out[y_after[x]:, x] = OVERLAP

# Arrow from "before" down to "after", spanning the largest gap.
x = int((before - after).argmax())
top, bottom = y_before[x], y_after[x] - 1
out[top:bottom + 1, x:x + 2] = GRAY  # 2px shaft
for k in range(1, 3):
    # Solid head, widening 1px per side every 2px up so it stays narrow.
    y = bottom - 2 * k
    out[y:y + 2, x - k:x + 2 + k] = GRAY

Image.fromarray(out.astype(np.uint8)).save(HERE / "cover.png")
print(f"gap {before[x] - after[x]:.2f} at x={x}")
