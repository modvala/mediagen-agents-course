"""Make one JPEG grid from the images of one run.

One row for each request (prompt), one column for each image in the request.
The label of each row shows the prompt number and the inference steps.

Usage (from the repository root, with Pillow from the course environment):
    uv run --frozen --project upstream python tools/make_grid.py <run folder> <grid.jpg>

The run folder must have metrics.json and the files asset-<row>-<column>.png.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

run, out = Path(sys.argv[1]), Path(sys.argv[2])
config = json.loads((run / "metrics.json").read_text())["config"]
steps = config["params"]["num_inference_steps"]
cols = config["n_per_request"]
W, H, GAP, LABEL = 288, 512, 6, 150  # one image is scaled to W x H (9:16)

grid = Image.new("RGB", (LABEL + cols * (W + GAP), len(steps) * (H + GAP) - GAP), "white")
draw = ImageDraw.Draw(grid)
font = ImageFont.load_default(size=26)
for r, s in enumerate(steps):
    y = r * (H + GAP)
    draw.text((14, y + H // 2 - 34), f"Prompt {r + 1}", fill="#222", font=font)
    draw.text((14, y + H // 2 + 4), f"{s} steps", fill="#666", font=font)
    for c in range(cols):
        img = Image.open(run / f"asset-{r:03d}-{c}.png").convert("RGB").resize((W, H), Image.LANCZOS)
        grid.paste(img, (LABEL + c * (W + GAP), y))
grid.save(out, quality=82, optimize=True, progressive=True)
print(grid.size, out.stat().st_size // 1024, "KB")
