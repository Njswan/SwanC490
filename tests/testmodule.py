import pytest
import vosk
import time
import requests
import sqlite3

from main import MODEL_PATH, check_model, file_transcription
from HttpClient import login, getmeetingrooms, bookroom, getbookings, delmeeting
from Agent0 import search
from dbmang import addroom, removeroom, changecapacity


@pytest.fixture(scope="session")
def auth_token():
    token = login()
    # This will show up in your terminal
    return token


def test_agenttest(monkeypatch, capsys):
    accesstoken = login()
    ts = int(time.time())

    rand_min = (ts % 44) + 1
    rand_day = (ts % 28) + 1
    rand_month = (ts % 12) + 1
    rand_year = 2028 + (ts % 20)

    start_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min:02d} AM"
    end_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min + 15:02d} AM"
    inputs = iter([start_time, end_time, "4"])  # start_time  # end_time  # room_id
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    new_id = bookroom(accesstoken)
    print(new_id)
    captured = capsys.readouterr()
    print(f"\n\nTranscribed: {captured.out}\n")
    monkeypatch.setattr("builtins.input", lambda _: "voice.wav")
    check_model()
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)
    file_transcription(recognizer)
    with open("Filetranscript.txt", "r") as f:
        f.read()
    captured = capsys.readouterr()
    print(f"\n\nTranscribed: {captured.out}\n")
    print(new_id)
    captured = capsys.readouterr()
    print(f"\n\nTranscribed: {captured.out}\n")
    result = search()
    capsys.readouterr()  # clear the buffer
    assert (
        result is not None and "Success" in result
    ), f"LLM response missing 'Success,': {result[:200] if result else 'None'}"
    monkeypatch.setattr("builtins.input", lambda _: str(new_id))
    delmeeting(accesstoken)
    captured = capsys.readouterr()


def test_file_transcription(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "clinton.wav")

    check_model()
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    file_transcription(recognizer)

    with open("Filetranscript.txt", "r") as f:
        content = f.read()

    captured = capsys.readouterr()
    print(f"\n\nTranscribed: {captured.out}\n")

    assert len(content.strip()) > 0, "No speech detected"


def test_httpclientlogin(capsys):
    login()
    captured = capsys.readouterr()
    assert "200" in captured.out
    assert "Token Successfully generated" in captured.out
    print(f"\n{captured.out}")


def test_httpclientgetbookings(capsys, auth_token):
    getmeetingrooms(auth_token)
    captured = capsys.readouterr()

    # Check successful response
    assert "200" in captured.out

    # Parse the actual list from output (or better: have getmeetingrooms return the data)
    import re

    match = re.search(r"Metting Rooms Available: (\[.*\])", captured.out)
    assert match, "No room list found in output"

    rooms = eval(match.group(1))  # or use ast.literal_eval for safety

    # Test STRUCTURE, not exact values
    assert isinstance(rooms, list), "Response should be a list"
    assert len(rooms) > 0, "Should have at least one room"

    for room in rooms:
        assert "id" in room, "Room should have an id"
        assert "room_name" in room, "Room should have a room_name"
        assert "capacity" in room, "Room should have a capacity"
        assert isinstance(room["id"], int), "id should be int"
        assert isinstance(room["capacity"], int), "capacity should be int"
        assert room["capacity"] >= 0, "capacity should be non-negative"


def test_stomprtest(capsys, auth_token, monkeypatch):
    ts = int(time.time())

    rand_min = (ts % 44) + 1
    rand_day = (ts % 28) + 1
    rand_month = (ts % 12) + 1
    rand_year = 2028 + (ts % 20)

    start_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min:02d} AM"
    end_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min + 15:02d} AM"
    inputs = iter([start_time, end_time, "2"])  # start_time  # end_time  # room_id
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    bookroom(auth_token)
    captured = capsys.readouterr()
    assert "201" in captured.out
    inputs = iter([start_time, end_time, "2"])  # start_time  # end_time  # room_id
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    bookroom(auth_token)
    captured = capsys.readouterr()
    print(f"\n{captured.out}")
    assert "400" in captured.out
    print(f"\n{captured.out}")
    getbookings(auth_token)


def test_createroom():
    addroom("Test", 4, db_path="testdb.sqlite3")

    conn = sqlite3.connect("testdb.sqlite3")
    row = conn.execute(
        "SELECT * FROM booking_meetingroom WHERE room_name = ?", ("Test",)
    ).fetchone()

    print(row)
    assert row[1] == "Test"
    conn.execute("DELETE FROM booking_meetingroom WHERE room_name = ?", ("Test",))
    conn.commit()
    conn.close()


def test_deleteroom():
    addroom("Test", 4, db_path="testdb.sqlite3")
    conn = sqlite3.connect("testdb.sqlite3")
    row = conn.execute(
        "SELECT * FROM booking_meetingroom WHERE room_name = ?", ("Test",)
    ).fetchone()
    print(row)
    assert row[1] == "Test"
    roomid = row[0]
    removeroom(roomid, db_path="testdb.sqlite3")
    row = conn.execute(
        "SELECT * FROM booking_meetingroom WHERE room_name = ?", ("Test",)
    ).fetchone()
    print(row)
    assert row is None


def test_chcap():
    addroom("Test", 4, db_path="testdb.sqlite3")
    conn = sqlite3.connect("testdb.sqlite3")
    row = conn.execute(
        "SELECT * FROM booking_meetingroom WHERE room_name = ?", ("Test",)
    ).fetchone()
    print(row)
    roomid = row[0]
    assert row[2] == 4
    changecapacity(roomid, 5, db_path="testdb.sqlite3")
    row = conn.execute(
        "SELECT * FROM booking_meetingroom WHERE room_name = ?", ("Test",)
    ).fetchone()
    print(row)
    assert row[2] == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
