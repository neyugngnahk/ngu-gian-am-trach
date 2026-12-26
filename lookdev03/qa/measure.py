"""Recheck the report with Python 3, Pillow and NumPy. Read-only, no image processing output."""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / ".agents/skills/ngu-gian-am-trach-lookdev/assets"

# Pixel rectangles at 1344 x 756, right and bottom bounds excluded.
SCENES = {
    "shrine": ("Lookdev_02_FPS_GianGiua_CotTran.jpg", {
        "Bình phong phải": (1180, 309, 1295, 451),
        "Sàn phải": (833, 645, 1090, 723),
        "Vôi sau bàn thờ": (473, 184, 601, 280),
        "Trụ ngang dây": (678, 175, 751, 450),
        "Thân dưới cột": (687, 470, 744, 589),
    }),
    "exterior": ("Lookdev_01_Exterior_SanGieng.jpg", {
        "Mái trái": (186, 246, 401, 411),
        "Mái phải": (726, 211, 850, 329),
        "Gạch sân": (780, 551, 867, 621),
        "Trời giữa khung": (389, 20, 809, 105),
    }),
}


def sample(path, regions):
    with Image.open(path) as image:
        if image.size != (1344, 756) or image.mode != "RGB":
            raise ValueError(f"Expected RGB 1344x756: {path}")
        values = np.asarray(image)
    # Display-code luma, not a linear-light or perceptual similarity score.
    return [np.median(values[y:v, x:u] @ [0.2126, 0.7152, 0.0722])
            for x, y, u, v in regions.values()]


if __name__ == "__main__":
    print(f"{'Vùng':20s}  Concept      02      03")
    for view, (ref, regions) in SCENES.items():
        paths = [ART / ref, ROOT / f"game02/reports/house-02-{view}.jpg",
                 HERE / f"shots/{view}.jpg"]
        for name, *metrics in zip(regions, *(sample(p, regions) for p in paths)):
            print(f"{name:20s}", *(f"{v:7.1f}" for v in metrics))

