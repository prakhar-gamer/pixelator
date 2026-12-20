from pathlib import Path
from PIL import Image
import pygame

#check if the file already exists before exporting it
def pixelateFilter(inputFilePath, outputFilePath, pixel_size):
    img = Image.open(inputFilePath)

    smallW = max(1, img.width // pixel_size)
    smallH = max(1, img.height // pixel_size)

    smallImg = img.resize((smallW, smallH), resample = Image.Resampling.BILINEAR)

    pixelated = smallImg.resize(img. size, resample=Image.Resampling.NEAREST)

    pixelated.save(outputFilePath)
    print(f"Save to {outputPath.resolve()}")


#Launch up the pygame window
pygame.init()
WIDTH, HIEGHT = 800, 650
screen = pygame.display.set_mode((WIDTH, HIEGHT))
font = pygame.font.SysFont("Helvetica", 32)
sample = font.render("hello world, this is a very awesome app", True, (220, 220, 220))
pygame.display.set_caption("pixelator")

directory = Path(__file__).parent
items = []
y = 40
selectedItem = None
previewItem = None

#sets up file display
for item in directory.iterdir():
    text = font.render(item.name, True, (220, 220, 220))
    rect = text.get_rect(topleft=(40, y))
    items.append((item, text, rect))
    y += 40

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        #click detection of the file
        if event.type == pygame.MOUSEBUTTONDOWN:
            for item, text, rect in items:
                if rect.collidepoint(event.pos):
                    selectedItem = item
                    #displays the image
                    if item.suffix.lower() == ".png":
                        img = Image.open(item).convert("RGB")
                        img.thumbnail((300, 300))
                        previewItem = pygame.image.fromstring(img.tobytes(), img.size, img.mode)
                    else:
                        previewItem = None
                    print(f"Clicked: {item.name}")

    screen.fill((30, 30, 30))
    for item, text, rect in items:
        if item == selectedItem:
            pygame.draw.rect(screen, (70, 110, 180), rect.inflate(16, 8), border_radius = 5)
        screen.blit(text, rect)
    if previewItem is not None:
        screen.blit(previewItem, (450, 50))
    pygame.display.flip()


pygame.quit()




#cli setup rn

# items = []
0

# 
#     print(item)
#     items.append(item)

# print("what item do u want to pixelated (type the number)")
# answer = int(input("Number: "))
# file = items[max(0, min(answer, len(items) - 1))]

# outputPath = file.parent / f"{file.stem}_pixel.png"
# print(file)

# pixelateFilter(file, outputPath, 4)

# print("done")