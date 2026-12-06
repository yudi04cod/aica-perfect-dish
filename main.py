#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Standard library only; fully deterministic output.
"""

import os

RECIPE = """RENDANG DAGING SAPI
Slow-braised beef in spiced coconut milk, from West Sumatra - dark, rich, fragrant.

Ingredients (serves 4): beef chuck 500 g, cut in 4 cm cubes; coconut milk 400 ml; shallots 6; garlic 4 cloves; ginger 3 cm; galangal 3 cm; turmeric 2 cm; red chillies 5; lemongrass 2 stalks, bruised; kaffir lime leaves 3; bay leaves 2; cinnamon 1 stick; star anise 1; tamarind paste 1 tsp; salt 1 tsp; palm sugar 1 tsp; toasted coconut (kerisik) 2 tbsp.

Method: Blend shallots, garlic, ginger, galangal, turmeric and chillies into a smooth paste. Simmer the paste with the lemongrass, leaves and spices in the coconut milk for 10 minutes until fragrant. Add beef, tamarind, salt and palm sugar. Cook on the lowest heat 2.5-3 hours, stirring every 15 minutes, until the milk reduces to a dark, oily sauce clinging to the meat. Stir in the kerisik for the last 15 minutes. Rest 10 minutes, then serve with steamed rice - beef so tender it falls apart at a touch, smoky, sweet, spiced."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
