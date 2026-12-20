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

#pixel slider settings
sliderRect = pygame.Rect(380, 400, 360, 10)
minPx, maxPx = 1, 64
pixelSize = 4
draggable = False

#sets up file display
for item in directory.iterdir():
    text = font.render(item.name, True, (220, 220, 220))
    rect = text.get_rect(topleft=(40, y))
    items.append((item, text, rect))
    y += 40

listArea = pygame.Rect(20, 20, WIDTH - 4, 260)
scrollY = 0


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and previewItem is not None:
            if sliderRect.inflate(0, 24).collidepoint(event.pos):
                draggable = True

        if event.type == pygame.MOUSEBUTTONUP:
            draggable = False
        
        #click detection of the file
        if event.type == pygame.MOUSEBUTTONDOWN and listArea.collidepoint(event.pos):
            for item, text, rect in items:
                if rect.move(0, scrollY).collidepoint(event.pos):
                    selectedItem = item
                    #displays the image
                    if item.suffix.lower() == ".png":
                        img = Image.open(item).convert("RGB")
                        img.thumbnail((300, 250))
                        previewItem = pygame.image.fromstring(img.tobytes(), img.size, img.mode)
                    else:
                        previewItem = None
                    print(f"Clicked: {item.name}")

        #scroll wheel
        if event.type == pygame.MOUSEWHEEL:
            scrollY += event.y * 25

            maxScroll = max(0, (len(items) * 40) - listArea.height + 20)
            scrollY = max(-maxScroll, min(0, scrollY))

    if draggable:
        mouseX = pygame.mouse.get_pos()[0]
        ratio = (max(sliderRect.left, min(mouseX, sliderRect.right)) - sliderRect.left) / sliderRect.width
        pixelSize = int(minPx + ratio * (maxPx - minPx))
    screen.fill((30, 30, 30))

    pygame.draw.rect(screen, (60, 60, 65), listArea, width=2, border_radius=6)

    screen.set_clip(listArea)
    for item, text, rect in items:
        shiftedRect = rect.move(0, scrollY)
        if item == selectedItem:
            pygame.draw.rect(screen, (70, 110, 180), shiftedRect.inflate(16, 8), border_radius = 5)
        screen.blit(text, shiftedRect)
    screen.set_clip(None)
    if previewItem is not None:
        screen.blit(previewItem, (40, listArea.bottom + 20))

        #renders the slider
        pygame.draw.rect(screen, (90, 90, 100), sliderRect, border_radius= 5)
        knobX = sliderRect.left + int(((pixelSize - minPx) / (maxPx-minPx)) * sliderRect.width)
        pygame.draw.circle(screen, (255, 255, 255), (knobX, sliderRect.centery), 12)
        label = font.render(f"pixel size: {pixelSize}", True, (220, 220, 220))
        screen.blit(label, (sliderRect.left, sliderRect.top - 45))

    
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