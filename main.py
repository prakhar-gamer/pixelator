from pathlib import Path
from PIL import Image

#check if the file already exists before exporting it
def pixelateFilter(inputFilePath, outputFilePath, pixel_size):
    img = Image.open(inputFilePath)

    smallW = max(1, img.width // pixel_size)
    smallH = max(1, img.height // pixel_size)

    smallImg = img.resize((smallW, smallH), resample = Image.Resampling.BILINEAR)

    pixelated = smallImg.resize(img. size, resample=Image.Resampling.NEAREST)

    pixelated.save(outputFilePath)
    print(f"Save to {outputPath.resolve()}")


directory = Path(__file__).parent
items = []

for item in directory.iterdir():
    print(item)
    items.append(item)

print("what item do u want to pixelated (type the number)")
answer = int(input("Number: "))
file = items[max(0, min(answer, len(items) - 1))]

outputPath = file.parent / f"{file.stem}_pixel.png"
print(file)

pixelateFilter(file, outputPath, 4)

print("done")