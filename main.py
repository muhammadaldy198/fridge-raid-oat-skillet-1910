# Crispy-edged oats, soft eggs, cool yogurt: contrast is what makes this fridge raid feel like a real breakfast.
import os

RECIPE = """Savory Oat Skillet with Egg Ribbons & Yogurt-Chili Swirl

10-minute high-protein breakfast, one pan, student fridge staples.

Ingredients (1 serving):
- 50g rolled oats
- 200ml water
- 80g frozen peas (or mixed veg)
- 3 eggs
- 100g Greek yogurt
- 1 tsp oil
- 1/2 tsp salt, black pepper to taste
- 1 tsp chili crisp or hot sauce

Method:
1. (0-1 min) Heat oil in a pan on medium. Add oats, water, peas, half the salt. Stir.
2. (1-5 min) Simmer, stirring often, until creamy and thick enough to hold a spoon trail.
3. (5-7 min) Press oats flat across the pan. Leave untouched so edges crisp and turn golden.
4. (7-9 min) Whisk eggs with remaining salt and pepper. Push oats aside, pour eggs into the empty side, stir gently into soft ribbons, then fold through.
5. (9-10 min) Slide onto a plate, dollop yogurt on top, finish with chili crisp/hot sauce and pepper. Eat at once.

Protein: ~35g (eggs ~18g, yogurt ~10g, oats ~6g, peas ~3g). One pan, one hob."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
