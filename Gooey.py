from nicegui import ui
from dbmang import addroom, removeroom, getrooms, changecapacity, get_data
ui.add_head_html('<link href="https://fonts.googleapis.com/css2?family=Roboto&display=swap" rel="stylesheet">')


def dashboard():
    ui.label("BRIDGEWATER STATE UNIVERSITY MEETING ROOM ADMIN PANEL").style('font-family: Roboto')
    ui.separator().style('width: 100%; height: 10px; color: black')


    ui.label("")
def handle_add():
    ui.label("ADD Meeting Room")
    name_input = ui.input("Room Name")
    capacity_input = ui.input("Capacity")
    name_input.value = ''
    capacity_input.value = None
    ui.button('Add Room', on_click=lambda: (addroom(name_input.value, capacity_input.value),    ui.notify(f'Added Room: {name_input.value} with Capacity {capacity_input.value}'))).classes('mt-auto')

def handle_rem():
    ui.label("REMOVE Meeting Room")
    id_input = ui.input("Room ID")
    ui.button('Remove Room', on_click=lambda:( removeroom(id_input.value),ui.notify(f'Removed Room Number: {id_input.value}')
)).classes('mt-auto')

dashboard()
def displaycurrrooms():
    ui.label("Current Meeting Rooms")
    columns, rows = get_data()
    for i, row in enumerate(rows):
        row['_id'] = i

    ui.table(
        columns=[{'name': col, 'label': col, 'field': col, 'sortable': True} for col in columns],
        rows=rows,
        row_key='_id',
    ).props('virtual-scroll').style('max-height:400px')


def chcapacity():
    ui.label("Change Room Capacity")
    id_input = ui.input("Enter Room ID")
    capinput = ui.input("Enter New Room Capacity")
    ui.button('Change Room Capacity', on_click=lambda:( changecapacity(id_input.value,capinput.value),ui.notify(f'Changed Room Number {id_input.value} Capacity To {capinput.value}, Please enjoy the rest of your day.'))).classes('mt-auto')

with ui.row().classes('items-start'):
    with ui.column().style('min-height: 200px'):
        handle_add()
    with ui.column().style('min-height: 218px'):
        handle_rem()
    with ui.column().style('min-height: 200px'):
        chcapacity()
    with ui.column().style('min-height: 200px'):
        displaycurrrooms()


ui.run()


