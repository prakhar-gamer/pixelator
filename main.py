from pathlib import Path
from PIL import Image
import pygame
import sys


def loadFiles():
    newItems = []
    y = 40
    for item in directory.iterdir():
        text = font.render(item.name, True, (220, 220, 220))
        rect = text.get_rect(topleft=(40, y))
        newItems.append((item,text, rect))
        y += 40
    return newItems

#live pixel preview
def makePixelPreview(pilImg, pixelSize):
    smallW = max(1, pilImg.width // pixelSize)
    smallH = max(1, pilImg.height // pixelSize)
    smallImg = pilImg.resize((smallW, smallH), resample = Image.Resampling.BILINEAR)
    pixelated = smallImg.resize(pilImg.size, resample=Image.Resampling.NEAREST)

    return pygame.image.fromstring(pixelated.tobytes(), pixelated.size, pixelated.mode)


#check if the file already exists before exporting it
def pixelateExportFilter(inputFilePath, outputFilePath, pixel_size):
    img = Image.open(inputFilePath)

    scale = max(1, img.width / 300, img.height / 250)
    smallW = max(1, int(img.width // (pixel_size * scale)))
    smallH = max(1, int(img.height // (pixel_size*scale)))

    smallImg = img.resize((smallW, smallH), resample = Image.Resampling.BILINEAR)

    pixelated = smallImg.resize(img. size, resample=Image.Resampling.NEAREST)

    pixelated.save(outputFilePath)
    print(f"Save to {outputFilePath.resolve()}")


#Launch up the pygame window
pygame.init()
WIDTH, HIEGHT = 800, 650
screen = pygame.display.set_mode((WIDTH, HIEGHT))
font = pygame.font.SysFont("Helvetica", 28)
sample = font.render("hello world, this is a very awesome app", True, (220, 220, 220))
pygame.display.set_caption("pixelator")



if getattr(sys, "frozen", False):
    directory = Path(sys.executable).parent
else:
    directory = Path(__file__).parent

items = loadFiles()
y = 40
selectedItem = None
previewItem = None

#pixel slider settings
minPx, maxPx = 1, 64
pixelSize = 4
draggable = False

#pixelPreview
baseImg = None
pixelPreview = None

sliderRect = pygame.Rect(40, 590, 288, 8)


exportBtn = pygame.Rect(0, 0, 160, 44)
exportText = font.render("export", True, (255, 255, 255))
exportedText = font.render("exported!", True, (255, 255, 255))
exportBtn.bottomright = (WIDTH - 20, HIEGHT - 20)
exported = False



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
            elif exportBtn.collidepoint(event.pos):
                outputPath = selectedItem.parent / f"{selectedItem.stem}_pixel.png"
                pixelateExportFilter(selectedItem, outputPath, pixelSize)
                items = loadFiles()
                exported = True
                

        if event.type == pygame.MOUSEBUTTONUP:
            draggable = False
        
        #click detection of the file
        if event.type == pygame.MOUSEBUTTONDOWN and listArea.collidepoint(event.pos):
            for item, text, rect in items:
                if rect.move(0, scrollY).collidepoint(event.pos):
                    selectedItem = item
                    exported = False
                    #displays the image
                    if item.suffix.lower() == ".png":
                        baseImg = Image.open(item).convert("RGB")
                        baseImg.thumbnail((300, 250))
                        previewItem = pygame.image.fromstring(baseImg.tobytes(), baseImg.size, baseImg.mode)
                        pixelPreview = makePixelPreview(baseImg, pixelSize)
                    else:
                        previewItem = None
                        baseImg = None
                        pixelPreview = None

                    print(f"Clicked: {item.name}")

        #scroll wheel
        if event.type == pygame.MOUSEWHEEL:
            scrollY += event.y * 25

            maxScroll = max(0, (len(items) * 40) - listArea.height + 20)
            scrollY = max(-maxScroll, min(0, scrollY))

    if draggable:
        mouseX = pygame.mouse.get_pos()[0]
        ratio = (max(sliderRect.left, min(mouseX, sliderRect.right)) - sliderRect.left) / sliderRect.width
        newSize = int(minPx + ratio * (maxPx - minPx))
        if newSize != pixelSize:
            pixelSize = newSize
            exported = False
            if baseImg is not None:
                pixelPreview = makePixelPreview(baseImg, pixelSize)

    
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
        screen.blit(pixelPreview, (380, listArea.bottom + 20))

        #renders the slider
        pygame.draw.rect(screen, (90, 90, 100), sliderRect, border_radius= 4)
        knobX = sliderRect.left + int(((pixelSize - minPx) / (maxPx-minPx)) * sliderRect.width)
        pygame.draw.circle(screen, (255, 255, 255), (knobX, sliderRect.centery), 10)
        label = font.render(f"pixel size: {pixelSize}", True, (220, 220, 220))
        screen.blit(label, (sliderRect.left, sliderRect.top - 45))

        # renders the export button
        btnColor = (80, 110, 160) if exported else (60, 150, 90)
        btnText = exportedText if exported else exportText
        pygame.draw.rect(screen, btnColor, exportBtn, border_radius=8)
        textRect = btnText.get_rect(center=exportBtn.center)
        screen.blit(btnText, textRect)

    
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