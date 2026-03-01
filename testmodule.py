import pytest
import vosk
import time

from main import MODEL_PATH, check_model, file_transcription
from HttpClient import login, getmeetingrooms, bookroom, getbookings, savebooking,delmeeting
from Agent0 import search


@pytest.fixture(scope="session")
def auth_token():
    token = login()
    # This will show up in your terminal
    return token

def test_agenttest(monkeypatch,capsys):
    accesstoken = login()
    ts = int(time.time())

    rand_min = (ts % 44) + 1
    rand_day = (ts % 28) + 1
    rand_month = (ts % 12) + 1
    rand_year = 2028 + (ts % 20)

    start_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min:02d} AM"
    end_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min + 15:02d} AM"
    inputs = iter([
        start_time,  # start_time
        end_time,  # end_time
        '4'  # room_id
    ])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    new_id = bookroom(accesstoken)
    print(new_id)
    captured = capsys.readouterr()
    print(f'\n\nTranscribed: {captured.out}\n')
    monkeypatch.setattr('builtins.input', lambda _: 'voice.wav')
    check_model()
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)
    file_transcription(recognizer)
    with open('Filetranscript.txt', 'r') as f:
        content = f.read()
    captured = capsys.readouterr()
    print(f'\n\nTranscribed: {captured.out}\n')
    print(new_id)
    captured = capsys.readouterr()
    print(f'\n\nTranscribed: {captured.out}\n')
    result = search()
    capsys.readouterr()  # clear the buffer
    assert result is not None and "Success" in result, f"LLM response missing 'Success,': {result[:200] if result else 'None'}"
    monkeypatch.setattr('builtins.input', lambda _: str(new_id) )
    delmeeting(accesstoken)
    captured = capsys.readouterr()


def test_file_transcription(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda _: 'clinton.wav')

    check_model()
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    file_transcription(recognizer)

    with open('Filetranscript.txt', 'r') as f:
        content = f.read()

    captured = capsys.readouterr()
    print(f'\n\nTranscribed: {captured.out}\n')

    assert len(content.strip()) > 0, 'No speech detected'


def test_httpclientlogin(capsys):
    login()
    captured = capsys.readouterr()
    assert "200" in captured.out
    assert "Token Successfully generated" in captured.out
    print(f'\n{captured.out}')


def test_httpclientgetbookings(capsys, auth_token):
    getmeetingrooms(auth_token)
    captured = capsys.readouterr()
    assert "200" in captured.out
    assert "[{'id': 1, 'room_name': 'Room A', 'capacity': 4}, {'id': 2, 'room_name': 'Room B', 'capacity': 10}, {'id': 3, 'room_name': 'Room C', 'capacity': 3}, {'id': 4, 'room_name': 'DMF 473', 'capacity': 12}, {'id': 5, 'room_name': 'DMF 471', 'capacity': 12}, {'id': 6, 'room_name': 'DMF 363', 'capacity': 24}, {'id': 7, 'room_name': 'DMF Small Office', 'capacity': 4}, {'id': 8, 'room_name': 'Welcome Center 206', 'capacity': 15}, {'id': 9, 'room_name': 'Welcome Center 210', 'capacity': 20}, {'id': 10, 'room_name': '9', 'capacity': 20}, {'id': 11, 'room_name': '9', 'capacity': 20}]" in captured.out
    print(f'\n{captured.out}')


def test_stomprtest(capsys, auth_token, monkeypatch):
    ts = int(time.time())

    rand_min = (ts % 44) + 1
    rand_day = (ts % 28) + 1
    rand_month = (ts % 12) + 1
    rand_year = 2028 + (ts % 20)

    start_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min:02d} AM"
    end_time = f"{rand_year}-{rand_month:02d}-{rand_day:02d} 11:{rand_min + 15:02d} AM"
    inputs = iter([
        start_time,  # start_time
        end_time,  # end_time
        '4'  # room_id
    ])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    bookroom(auth_token)
    captured = capsys.readouterr()
    assert "201" in captured.out
    inputs = iter([
        start_time,  # start_time
        end_time,  # end_time
        '4'  # room_id
    ])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    bookroom(auth_token)
    captured = capsys.readouterr()
    print(f'\n{captured.out}')
    assert "400" in captured.out
    print(f'\n{captured.out}')
    getbookings(auth_token)


if __name__ == '__main__':
    pytest.main([__file__, '-v', '-s'])
