
from PIL import Image, ImageDraw
from pathlib import Path

DATA_DIR = Path("data/interim/synthetic_dataset")

CATEGORIES = {
    "packaging": ["box", "bottle", "strip"],
    "tablets_capsules": ["round_tablet", "oval_tablet", "capsule"]
}

def generate_dataset():
    for category, labels in CATEGORIES.items():
        for label in labels:
            folder = DATA_DIR / category / label
            folder.mkdir(parents=True, exist_ok=True)

            for i in range(5):
                image = Image.new(
                    "RGB", (300, 300), (245, 245, 245)
                )
                draw = ImageDraw.Draw(image)

                if label == "box":
                    draw.rectangle(
                        (75, 55, 225, 245),
                        fill=(190, 215, 240),
                        outline="black", width=3
                    )
                elif label == "bottle":
                    draw.rounded_rectangle(
                        (100, 75, 200, 245),
                        radius=20,
                        fill=(220, 220, 190),
                        outline="black", width=3
                    )
                elif label == "strip":
                    draw.rectangle(
                        (55, 105, 245, 195),
                        fill=(210, 210, 210),
                        outline="black", width=3
                    )
                elif label == "round_tablet":
                    draw.ellipse(
                        (90, 90, 210, 210),
                        fill=(230, 210, 190),
                        outline="black", width=3
                    )
                elif label == "oval_tablet":
                    draw.ellipse(
                        (65, 105, 235, 195),
                        fill=(210, 220, 235),
                        outline="black", width=3
                    )
                else:
                    draw.rounded_rectangle(
                        (65, 110, 235, 190),
                        radius=40,
                        fill=(220, 200, 220),
                        outline="black", width=3
                    )

                draw.text((10, 10), label.upper(), fill="black")

                image.save(folder / f"{label}_{i + 1}.png")

    print("Synthetic dataset generated successfully!")

if __name__ == "__main__":
    generate_dataset()
