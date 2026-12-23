import os

ENTRY = "INSPIRED-BY SANTAL 33 - 10 g concentrate, makes 50 g at 20%\nTop: cardamom CO2 0.30 g; violet leaf absolute (10% in ethanol) 0.20 g.\nHeart: orris butter 0.60 g; papyrus oil 0.40 g; Hedione 0.70 g.\nBase: Australian sandalwood oil 3.10 g; Atlas cedarwood oil 1.70 g; Iso E Super 2.00 g; ambroxan 0.55 g; leather accord (10% in ethanol) 0.25 g; musk 0.20 g. Total 10.00 g.\nMethod: weigh base, heart, then top into an amber bottle on a 0.01 g scale; swirl clear. Add perfumer's ethanol to 50.00 g total (20%), cap, shake 1 minute.\nMacerate 3-4 weeks cool and dark, shaking daily the first week; rest 48 hours, chill 2 hours, coffee-filter if cloudy. Creamy sandalwood leads; cedar and papyrus add the pencil-shaving edge, iris softens, cardamom lifts the opening.\nSafety: patch-test one drop inside the elbow, wait 24 hours, stop if irritated. Keep from eyes, flames and children; do not ingest. Home blending is not IFRA certification - check supplier limits."

MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
