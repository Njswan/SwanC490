import sqlite3
import csv


def addroom(name, capacity, db_path="db.sqlite3"):
    conn = sqlite3.connect(db_path)
    conn.execute(
        "INSERT INTO booking_meetingroom ( room_name, capacity, is_active) VALUES (?, ?, ?)",
        (str(name), str(capacity), True),
    )
    conn.commit()
    conn.close()


def removeroom(roomid, db_path="db.sqlite3"):
    conn = sqlite3.connect(db_path)
    delduserbookings = conn.execute(
        "SELECT * FROM booking_bookinghistory WHERE meeting_room_id = ?", (str(roomid),)
    ).fetchall()
    conn.execute("DELETE FROM booking_meetingroom WHERE id = ? ", (str(roomid),))
    conn.execute(
        "DELETE FROM booking_bookinghistory WHERE meeting_room_id = ?", (str(roomid),)
    )
    conn.commit()
    conn.close()
    with open("cancelled_bookings.csv", "a+", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "ID",
                "Start_Time",
                "End_Time",
                "Number_Of_Persons",
                "Booker_ID",
                "Meeting_Room_ID",
            ]
        )
        writer.writerows(delduserbookings)


def getrooms(db_path="db.sqlite3"):
    conn = sqlite3.connect(db_path)
    rooms = conn.execute("SELECT * FROM booking_meetingroom").fetchall()
    print(rooms)
    conn.commit()
    conn.close()
    return rooms


def get_data(db_path="db.sqlite3"):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT * FROM booking_meetingroom")
    columns = [desc[0] for desc in cursor.description]
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return columns, rows


def changecapacity(roomid, new_capacity, db_path="db.sqlite3"):
    conn = sqlite3.connect(db_path)
    conn.execute(
        "UPDATE booking_meetingroom SET capacity = ? WHERE id = ?",
        (str(new_capacity), str(roomid)),
    )
    conn.commit()
    conn.close()
