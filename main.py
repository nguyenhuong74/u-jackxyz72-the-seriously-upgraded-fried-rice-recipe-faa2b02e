#!/usr/bin/env python3
"""Write one seriously upgraded fried rice recipe to /output/entry.txt."""
import os

RECIPE = """BROWN-BUTTER MISO FRIED RICE (serves 2)
Nutty butter, salty miso, bright lime.
Need: 3 cups cold cooked rice; 2 beaten eggs + pinch salt; 150g diced chicken; 1 cup frozen peas/corn; 3 sliced spring onions; 2 minced garlic cloves; 1 tsp grated ginger; 2 tbsp butter; 1 tbsp oil.
Sauce: whisk 1 tbsp white miso, 1 tbsp soy, 1 tsp honey, 1 tsp lime juice, 1/2 tsp chilli.
1. High, wok smoking: oil + chicken 3-4 min, golden; remove.
2. Medium-high: butter 1 min, amber not black; eggs 30 sec, soft scramble; remove.
3. High: garlic, ginger, onion whites 20 sec. Rice flat 1 min, toss; repeat 3 min, crisp edges.
4. Peas/corn + chicken 1 min. Sauce round hot edge, toss 1 min. Fold egg + greens; more lime.
Variations: A) Kimchi-bacon: 3/4 cup kimchi, 80g bacon, no honey. B) Veggie: 150g crisp tofu, 100g mushrooms, 1 tsp sesame oil.
Tips: 1) Cold dry rice, break clumps. 2) Don't crowd; 2 batches if small. 3) Sauce last, little liquid, hottest pan: separate, smoky, never soggy.
"""


def main() -> None:
    text = RECIPE
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not (1 <= len(decoded) <= 1000) or not decoded.strip():
        raise ValueError(f"entry must be 1-1000 non-blank chars, got {len(decoded)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(decoded)


if __name__ == "__main__":
    main()
