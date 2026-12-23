import random
import time

speedMulti = 1
moveInterval = 0.1
lastMove = 0
gameOver = False
blockWidth = 60
movingX = 0
blockHeight = 60
maxLockResets = 8
score = 0
lockResets = 0
totalClearedRows = 0
fastFall = False
paused = False
blocks = []
lockDelay = 0.5
lockTimer = 0.0
width = 0
height = 0
columns = 0
rows = 0
shapes = [
    {
        "shape": [(0, 0), (0, 1), (0, 2), (0, 3)],
        "pivot": (0.5, 1.5) 
    },
    {
        "shape": [(0, 0), (-1, 0), (-1, 1), (-1, 2)],
        "pivot": (-1, 1)
    },
    {
        "shape": [(0, 0), (1, 0), (1, 1), (1, 2)],
        "pivot": (1, 1)
    },
    {
        "shape": [(0, 0), (1, 0), (1, 1), (0, 1)],
        "pivot": (0.5, 0.5)
    },
    {
        "shape": [(0, 0), (0, 1), (1, 1), (1, 2)],
        "pivot": (0, 1)
    },
    {
        "shape": [(0, 0), (0, 1), (-1, 1), (1, 1)],
        "pivot": (0, 1)
    },
    {
        "shape": [(0, 0), (0, 1), (-1, 1), (-1, 2)],
        "pivot": (-1, 1)
    },
]
kicks = [
    (0, 0),
    (-1, 0),
    (1, 0),
    (-2, 0),
    (2, 0),
    (0, -1)
]
activePiece = {
    "color": (1, 0, 0, 1),
    "x": 5 * blockWidth,
    "y": -3 * blockHeight,
    "shape": [(0, 0), (1, 0), (1, 1), (1, 2)],
    "pivot": (1, 1)
}
colorPalete = [
    (1, 0, 0, 1),
    (0, 1, 0, 1),
    (0, 0, 1, 1),
    (1, 1, 0, 1),
    (1, 0, 1, 1),
    (0, 1, 1, 1)
]
def setBoardSize(w, h):
    global width, height, columns, rows

    width = w
    height = h

    columns = width // blockWidth
    rows = height // blockHeight

def rotatePiece(piece):
    px, py = piece["pivot"]

    newShape = [
        (px - (y - py), py + (x - px))
        for x, y in piece["shape"]
    ]

    candidate = piece.copy()
    candidate["shape"] = newShape

    for kickX, kickY in kicks:
        newX = piece["x"] + kickX * blockWidth
        newY = piece["y"] + kickY * blockHeight

        if canPlacePiece(candidate, newX, newY):
            piece["shape"] = newShape
            piece["x"] = newX
            piece["y"] = newY
            resetLockDelay()
            return True
    return False

def clearRows():
    occupiedRows = {}

    for color, x, y in blocks:
        occupiedRows.setdefault(y, set()).add(x)

    fullRows = []

    for y, occupied in occupiedRows.items():
        if len(occupied) == columns:
            fullRows.append(y)

    blocks[:] = [
        block for block in blocks
        if block[2] not in fullRows
    ]

    for block in blocks:
        clearedBelow = sum(
            1 for rowY in fullRows
            if rowY > block[2]
        )

        block[2] += clearedBelow * blockHeight
    return len(fullRows)

def resetLockDelay():
    global lockTimer, lockResets

    if lockTimer > 0 and lockResets < maxLockResets:
        lockTimer = 0
        lockResets += 1

def generatePiece():
    definition = random.choice(shapes)

    return {
        "shape": definition["shape"].copy(),
        "pivot": definition["pivot"],
        "color": random.choice(colorPalete)
    }
nextPiece = generatePiece()

def spawnPiece():
    global activePiece, lockTimer, lockResets, nextPiece

    lockTimer = 0
    lockResets = 0

    activePiece = nextPiece.copy()
    nextPiece = generatePiece()

    column = columns // 2
    maxY = max(y for x, y in activePiece["shape"])

    activePiece["x"] = column * blockWidth
    activePiece["y"] = -(maxY + 1) * blockHeight

def hardDrop(piece):
    piece["y"] = getLandingY(piece)
    lockPiece(piece)

def makeBlocksFallNewtonThingy():
    global lockTimer

    blockSpeed = 600 if fastFall else 100
    blockSpeed *= speedMulti
    dt = 16 / 1000

    newY = activePiece["y"] + blockSpeed * dt
    landingY = getLandingY(activePiece)

    if newY >= landingY:
        activePiece["y"] = landingY
        lockTimer += dt

        if lockTimer >= lockDelay:
            lockPiece(activePiece)
    else:
        activePiece["y"] = newY
        lockTimer = 0
def lockPiece(piece):
    global gameOver, score, totalClearedRows
    minY = min(y for x, y in piece["shape"])
    top = piece["y"] + minY * blockHeight

    if top < 0:
        gameOver = True
        print("Game Over!")
        return
    
    for block in piece["shape"]:
        x = block[0] * blockWidth + piece["x"]
        y = block[1] * blockHeight + piece["y"]

        blocks.append([piece["color"], x, y])
    clearRowsAmount = clearRows()
    totalClearedRows += clearRowsAmount
    score += 100 * clearRowsAmount**2
    spawnPiece()

def getLandingY(piece):
    maxY = max(y for x, y in piece["shape"])
    landingY = height - (maxY + 1) * blockHeight

    for offsetX, offsetY in piece["shape"]:
        x = piece["x"] + offsetX * blockWidth
        y = piece["y"] + offsetY * blockHeight

        for color, blockX, blockY in blocks:
            overlapX = (
                x < blockX + blockWidth
                and x + blockWidth > blockX
            )

            isBelow = blockY >= y + blockHeight

            if overlapX and isBelow:
                collisionY = blockY - (offsetY + 1) * blockHeight
                landingY = min(landingY, collisionY)

    return landingY

def canPlacePiece(piece, newX, newY):
    for offsetX, offsetY in piece["shape"]:
        x = newX + offsetX * blockWidth
        y = newY + offsetY * blockHeight

        if x < 0 or x + blockWidth > columns * blockWidth:
            return False

        if y + blockHeight > height:
            return False

        for color, blockX, blockY in blocks:
            overlapX = (
                x < blockX + blockWidth
                and x + blockWidth > blockX
            )

            overlapY = (
                y < blockY + blockHeight
                and y + blockHeight > blockY
            )

            if overlapX and overlapY:
                return False

    return True

def update():
    global lastMove
    now = time.perf_counter()
    if gameOver or paused:
        return True
    if movingX != 0 and now - lastMove >= moveInterval:
        newX = activePiece["x"] + movingX * blockWidth

        if canPlacePiece(activePiece, newX, activePiece["y"]):
            activePiece["x"] = newX
            resetLockDelay()
        lastMove = now

    makeBlocksFallNewtonThingy()
    return True

def restartGame():
    global gameOver, movingX, fastFall, lastMove, score, totalClearedRows, nextPiece
    blocks.clear()
    gameOver = False
    movingX = 0
    fastFall = False
    lastMove = 0
    score = 0
    totalClearedRows = 0
    nextPiece = generatePiece() 
    spawnPiece()