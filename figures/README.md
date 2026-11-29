# Illustrated guide

Open [explore.html](explore.html) in a browser for four interactive steps. The HTML is self-contained and has no network dependencies. The animated [guide.gif](guide.gif) shows the same key deductions.

With Pillow 10.1 or later already available, run:

    python3 figures/make_guide.py

The numbers on the diagram are transition weights or bounds stated in the proof.

## Rotating coordinate model

The model illustrates Q3433; see the repo proof for the argument. Branch -1 means a, +1 means b. The origin precedes both branches.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
