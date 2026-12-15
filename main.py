import os

LINES = [
    "INES DUARTE SAME-FACE FORMULA",
    "FACE LOCK verbatim: Ines Duarte 34; oval 1.35x L/W; eyes 1 width apart; straight brows, scar R tail; straight nose; full lower lip; mole 4mm under L eye; straight hairline; center-part black jaw bob; olive matte skin, pores seen.",
    "STYLE+LIGHT LOCK: 35mm film, fine grain, unsmoothed; palette #2B2118 #C98B5E #E8DCC8 #5E6B4F; key L45 3200K, rim R, 4:1 contrast, soft shadows R.",
    "TEMPLATE: LOCK+SCENE[rain market] POSE[stand chin-level] WARDROBE[olive coat] CAMERA[50mm eye-level]; slots only, LOCK fixed.",
    "1 MARKET: LOCK+dawn rain, stand, olive coat; anchors hold, key L 3200K.",
    "2 TRAIN: LOCK+night window, seated 3/4, cream sweater; mole/scar same, shadows R.",
    "3 ROOF: LOCK+noon haze, walk in, dark coat; same anchors, key L beats noon.",
    "CHECK (NO=regenerate slot): spacing 1 width? mole+scar? bob center/jaw? shadows+rim R? hue outside palette? fingers 5, eyes match? grain fine, pores seen? YES all=keep.",
    "REUSE: swap anchors for any face; keep style/light/slots/checks.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(LINES) + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
