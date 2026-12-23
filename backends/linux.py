import gi
import cairo
import game
import renderer

gi.require_version("Gtk", "3.0")
gi.require_version("GtkLayerShell", "0.1")

from gi.repository import Gtk, Gdk, GLib, GtkLayerShell


def on_key_press(widget, event):
    if event.keyval == Gdk.KEY_Escape:
        Gtk.main_quit()
        return True

    if event.keyval == Gdk.KEY_r:
        game.restartGame()
        widget.queue_draw()
        return True

    if game.gameOver:
        return True

    if event.keyval == Gdk.KEY_Left:
        game.movingX = -1
    elif event.keyval == Gdk.KEY_Right:
        game.movingX = 1
    elif event.keyval == Gdk.KEY_Up:
        game.rotatePiece(game.activePiece)
    elif event.keyval == Gdk.KEY_Down:
        game.fastFall = True
    elif event.keyval == Gdk.KEY_space:
        game.hardDrop(game.activePiece)
    elif event.keyval == Gdk.KEY_f:
        game.speedMulti = 3 if game.speedMulti == 1 else 1
    else:
        return False

    return True


def on_key_release(widget, event):
    if event.keyval == Gdk.KEY_Left and game.movingX == -1:
        game.movingX = 0
    elif event.keyval == Gdk.KEY_Right and game.movingX == 1:
        game.movingX = 0
    elif event.keyval == Gdk.KEY_Down:
        game.fastFall = False


def on_focus_out(widget, event):
    game.paused = True
    game.movingX = 0
    game.fastFall = False

    widget.queue_draw()
    return False


def on_focus_in(widget, event):
    game.paused = False

    widget.queue_draw()
    return False


def on_resize(widget, allocation):
    game.setBoardSize(
        allocation.width,
        allocation.height
    )


def on_draw(widget, cr):
    if game.columns > 0 and game.rows > 0:
        renderer.render(cr)
    return False


def tick(win):
    if game.columns > 0 and game.rows > 0:
        game.update()
        win.queue_draw()

    return True


def run():
    win = Gtk.Window()

    GtkLayerShell.init_for_window(win)

    GtkLayerShell.set_keyboard_mode(
        win,
        GtkLayerShell.KeyboardMode.ON_DEMAND
    )

    GtkLayerShell.set_layer(
        win,
        GtkLayerShell.Layer.OVERLAY
    )

    for edge in (
        GtkLayerShell.Edge.TOP,
        GtkLayerShell.Edge.BOTTOM,
        GtkLayerShell.Edge.LEFT,
        GtkLayerShell.Edge.RIGHT,
    ):
        GtkLayerShell.set_anchor(win, edge, True)

    GtkLayerShell.set_exclusive_zone(win, -1)

    screen = win.get_screen()
    visual = screen.get_rgba_visual()

    if visual:
        win.set_visual(visual)

    win.set_app_paintable(True)

    win.connect("draw", on_draw)
    win.connect("destroy", Gtk.main_quit)
    win.connect("key-press-event", on_key_press)
    win.connect("key-release-event", on_key_release)
    win.connect("size-allocate", on_resize)
    win.connect("focus-out-event", on_focus_out)
    win.connect("focus-in-event", on_focus_in)

    win.show_all()

    region = cairo.Region(
        cairo.RectangleInt(0, 0, 380, 150)
    )

    win.input_shape_combine_region(region)

    GLib.timeout_add(16, tick, win)

    Gtk.main()