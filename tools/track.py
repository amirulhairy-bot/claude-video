"""Track a product (template) through a video and write its centre path into a config's ring.

Usage: python3 tools/track.py SRC CONFIG_JSON REF_TIME X Y W H
  REF_TIME, X, Y, W, H: a frame time and the product's box in 1080x1920 coordinates.
"""
import json
import subprocess
import sys

import cv2
import numpy as np

src, cfg_path = sys.argv[1:3]
ref_t, x, y, w, h = float(sys.argv[3]), *map(int, sys.argv[4:8])
W, H, FPS = 1080, 1920, 24
cfg = json.load(open(cfg_path))
rg = cfg["ring"]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H},fps={FPS}",
                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
tpl = frames[int(round(ref_t * FPS))][y:y + h, x:x + w]
pad = 220
path = []
cx, cy = x + w / 2, y + h / 2
for n in range(int(rg["start"] * FPS) - 2, min(len(frames), int(rg["end"] * FPS) + 3)):
    x0, y0 = int(max(0, cx - w / 2 - pad)), int(max(0, cy - h / 2 - pad))
    win = frames[n][y0:int(min(H, cy + h / 2 + pad)), x0:int(min(W, cx + w / 2 + pad))]
    res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED)
    _, score, _, loc = cv2.minMaxLoc(res)
    if score > 0.4:
        cx, cy = x0 + loc[0] + w / 2, y0 + loc[1] + h / 2
    path.append([round(n / FPS, 4), round(cx, 1), round(cy, 1)])
# light smoothing
arr = np.array(path)
for c in (1, 2):
    arr[:, c] = np.convolve(np.pad(arr[:, c], 2, mode="edge"), np.ones(5) / 5, mode="valid")
rg["track"] = arr.round(1).tolist()
json.dump(cfg, open(cfg_path, "w"), indent=1)
print(f"{len(path)} points; x {arr[:,1].min():.0f}-{arr[:,1].max():.0f}, y {arr[:,2].min():.0f}-{arr[:,2].max():.0f}")
