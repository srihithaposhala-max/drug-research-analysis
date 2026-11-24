
from PIL import Image, ImageDraw
from pathlib import Path

# Store artificial images separately from real data
OUTPUT_DIR = Path("data/interim/synthetic")

# Three artificial categories
CATEGORIES = ["sample_a", "sample_b", "sample_c"]

def generate_images():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for category_index, category in enumerate(CATEGORIES):
        category_dir = OUTPUT_DIR / category
        category_dir.mkdir(parents=True, exist_ok=True)

        for image_number in range(3):
            image = Image.new(
                "RGB",
                (300, 300),
                (245, 245, 245)
            )

            draw = ImageDraw.Draw(image)

            # Draw an artificial package
            draw.rounded_rectangle(
                (60, 60, 240, 240),
                radius=15,
                fill=(220, 230, 245),
                outline=(40, 60, 100),
                width=4
            )

            draw.text(
                (90, 120),
                category.upper(),
                fill=(20, 20, 20)
            )

            draw.text(
                (105, 155),
                f"TEST {image_number + 1}",
                fill=(20, 20, 20)
            )

            image_path = (
                category_dir / f"{category}_{image_number}.png"
            )

            image.save(image_path)

            print(f"Created: {image_path}")

if __name__ == "__main__":
    generate_images()
