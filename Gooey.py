from nicegui import ui, app
from customthemes import (
    apply_theme,
    reapply_theme,
    set_dark,
    is_dark,
    THEME_DATA,
    get_font,
    get_font_css,
    get_title_color,
    get_separator,
    get_text_color,
    get_label_color,
    load_all_fonts,
    current_theme,
)
from dbmang import addroom, removeroom, getrooms, changecapacity, get_data

load_all_fonts()

saved_theme = app.storage.user.get("theme", "Wizard")
saved_dark = app.storage.user.get("dark_mode", True)

dark = ui.dark_mode(saved_dark)
set_dark(saved_dark)


def styled_label(text):
    ff = get_font_css()
    lc = get_label_color()
    return ui.label(text).style(f"font-family: {ff}; color: {lc};")


def styled_button(text, on_click):
    ff = get_font_css()
    return (
        ui.button(text, on_click=on_click)
        .style(f"font-family: {ff};")
        .classes("mt-auto")
    )


def toggle_dark():
    dark.enable()
    set_dark(True)
    app.storage.user["dark_mode"] = True
    reapply_theme()
    refresh_all()


def toggle_light():
    dark.disable()
    set_dark(False)
    app.storage.user["dark_mode"] = False
    reapply_theme()
    refresh_all()


def change_theme(e):
    app.storage.user["theme"] = e.value
    apply_theme(e.value)
    refresh_all()


def refresh_all():
    dashboard.refresh()
    displaycurrrooms.refresh()
    handle_add.refresh()
    handle_rem.refresh()
    chcapacity.refresh()
    darkmode.refresh()
    footer_label.refresh()


def do_and_refresh(action):
    action()
    refresh_all()
    reapply_theme()


@ui.refreshable
def dashboard():
    ff = get_font_css()
    color = get_title_color()
    sep = get_separator()
    ui.label("BRIDGEWATER STATE UNIVERSITY MEETING ROOM ADMIN PANEL").style(
        f"font-family: {ff}; font-size: 2em; color: {color};"
    )
    ui.separator().style(f"background-color: {sep}; height: 3px;")


@ui.refreshable
def displaycurrrooms():
    ff = get_font_css()
    tc = get_title_color()
    lc = get_label_color()
    styled_label("Current Meeting Rooms")
    columns, rows = get_data()
    for i, row in enumerate(rows):
        row["_id"] = i
    ui.table(
        columns=[
            {"name": col, "label": col, "field": col, "sortable": True}
            for col in columns
        ],
        rows=rows,
        row_key="_id",
    ).props("virtual-scroll").style(
        f"max-height:400px; font-family: {ff}; color: {tc};"
    )


@ui.refreshable
def handle_add():
    styled_label("Add Meeting Room")
    name_input = ui.input("Room Name")
    capacity_input = ui.input("Capacity")
    name_input.value = ""
    capacity_input.value = None
    styled_button(
        "Add Room",
        on_click=lambda: (
            addroom(name_input.value, capacity_input.value),
            displaycurrrooms.refresh(),
            ui.notify(
                f"Added Room: {name_input.value} with Capacity {capacity_input.value}"
            ),
        ),
    )


@ui.refreshable
def handle_rem():
    styled_label("Remove Meeting Room")
    id_input = ui.input("Room ID")
    styled_button(
        "Remove Room",
        on_click=lambda: (
            removeroom(id_input.value),
            displaycurrrooms.refresh(),
            ui.notify(f"Removed Room Number: {id_input.value}"),
        ),
    )


@ui.refreshable
def chcapacity():
    styled_label("Change Room Capacity")
    id_input = ui.input("Enter Room ID")
    capinput = ui.input("Enter New Room Capacity")
    styled_button(
        "Change Room Capacity",
        on_click=lambda: (
            changecapacity(id_input.value, capinput.value),
            displaycurrrooms.refresh(),
            ui.notify(f"Changed Room {id_input.value} Capacity To {capinput.value}"),
        ),
    )


@ui.refreshable
def darkmode():
    ff = get_font_css()
    lc = get_label_color()
    with ui.row():
        styled_button("Light", on_click=toggle_light)
        styled_button("Dark", on_click=toggle_dark)
        ui.select(
            list(THEME_DATA.keys()),
            label="Theme",
            value=current_theme["name"],
            on_change=change_theme,
        ).style(f"font-family: {ff}; color: {lc};")


@ui.refreshable
def footer_label():
    ff = get_font_css()
    tc = get_text_color()
    ui.label("Delicately Handcrafted by Nicholas Swan").style(
        f"font-family: {ff}; color: {tc};"
    ).classes("w-full text-right mt-auto h-1")


apply_theme(saved_theme)
dashboard()

with ui.row().classes("items-start"):
    with ui.column().style("min-height: 200px"):
        handle_add()
    with ui.column().style("min-height: 219px"):
        handle_rem()
    with ui.column().style("min-height: 200px"):
        chcapacity()
    with ui.column().style("min-height: 200px"):
        displaycurrrooms()

with ui.footer():
    darkmode()
    footer_label()

ui.run(storage_secret="bsu-meeting-rooms",title="BSU Meeting Rooms Admin Panel")
