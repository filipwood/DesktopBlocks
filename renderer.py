import cairo
import game


def drawPiece(cr, piece):
    for offsetX, offsetY in piece["shape"]:
        x = piece["x"] + offsetX * game.blockWidth
        y = piece["y"] + offsetY * game.blockHeight

        draw_block(cr, x, y, piece["color"])


def draw_block(cr, x, y, color):
    r, g, b, a = color

    if game.paused:
        a *= 0.35

    cr.set_source_rgba(r, g, b, a)
    cr.rectangle(x, y, game.blockWidth, game.blockHeight)
    cr.fill_preserve()

    cr.set_source_rgba(0, 0, 0, a)
    cr.set_line_width(2)
    cr.stroke()


def drawGhost(cr, piece):
    ghost = piece.copy()
    ghost["y"] = game.getLandingY(piece)

    r, g, b, a = ghost["color"]
    ghost["color"] = (r, g, b, 0.2)

    drawPiece(cr, ghost)


def drawHUD(cr):
    cr.set_source_rgba(1, 1, 1, 1)
    cr.set_font_size(24)

    cr.move_to(20, 40)
    cr.show_text(f"Score: {game.score}")

    cr.move_to(20, 80)
    cr.show_text(f"Total cleared rows: {game.totalClearedRows}")

    cr.set_font_size(16)

    cr.move_to(20, 105)
    cr.show_text(
        f"Speed multiplier: {game.speedMulti}, "
        "press F to change it"
    )

    cr.move_to(20, 130)

    if game.gameOver:
        cr.show_text("Game Over - Press R to restart")
    elif game.paused:
        cr.show_text("Paused - Click here to resume")

    drawNextPiece(cr)


def drawNextPiece(cr):
    preview = game.nextPiece.copy()

    panelWidth = 140
    panelHeight = 140

    panelX = game.width - panelWidth - 20
    panelY = 20

    # Przezroczyste białe tło
    cr.set_source_rgba(1, 1, 1, 0.15)
    cr.rectangle(
        panelX, panelY,
        panelWidth, panelHeight
    )
    cr.fill()

    # Nagłówek
    cr.set_source_rgba(1, 1, 1, 1)
    cr.set_font_size(16)
    cr.move_to(panelX + 12, panelY + 22)
    cr.show_text("Next")

    minX = min(x for x, y in preview["shape"])
    minY = min(y for x, y in preview["shape"])
    maxX = max(x for x, y in preview["shape"])
    maxY = max(y for x, y in preview["shape"])

    scale = 0.35

    shapeWidth = (maxX - minX + 1) * game.blockWidth * scale
    shapeHeight = (maxY - minY + 1) * game.blockHeight * scale

    preview["x"] = -minX * game.blockWidth
    preview["y"] = -minY * game.blockHeight

    cr.save()

    cr.translate(
        panelX + (panelWidth - shapeWidth) / 2,
        panelY + 30 + (panelHeight - 30 - shapeHeight) / 2
    )

    cr.scale(scale, scale)

    drawPiece(cr, preview)

    cr.restore()


def render(cr):
    # Wyczyszczenie poprzedniej klatki
    cr.set_source_rgba(0, 0, 0, 0)
    cr.set_operator(cairo.OPERATOR_SOURCE)
    cr.paint()
    cr.set_operator(cairo.OPERATOR_OVER)

    # Nieruchome klocki
    for color, x, y in game.blocks:
        draw_block(cr, x, y, color)

    # Ghost Piece
    if not game.gameOver:
        drawGhost(cr, game.activePiece)

    # Aktywny kształt i HUD
    drawPiece(cr, game.activePiece)
    drawHUD(cr)

    return False