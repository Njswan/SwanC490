import time

import pytest
from HttpClient import login,getmeetingrooms,bookroom,getbookings,delmeeting
@pytest.fixture(scope="session")
def auth_token():
    token = login()
    return token
def test_httpclientlogin(monkeypatch, capsys):
    login()
    captured = capsys.readouterr()
    assert "200" in captured.out
    assert "Token Successfully generated" in captured.out
    print(f'\n{captured.out}')
def test_httpclientgetbookings(capsys,auth_token):
    getmeetingrooms(auth_token)
    captured = capsys.readouterr()
    assert "200" in captured.out
    assert "[{'id': 1, 'room_name': 'Room A', 'capacity': 4}, {'id': 2, 'room_name': 'Room B', 'capacity': 10}, {'id': 3, 'room_name': 'Room C', 'capacity': 3}, {'id': 4, 'room_name': 'DMF 473', 'capacity': 12}, {'id': 5, 'room_name': 'DMF 471', 'capacity': 12}, {'id': 6, 'room_name': 'DMF 363', 'capacity': 24}, {'id': 7, 'room_name': 'DMF Small Office', 'capacity': 4}, {'id': 8, 'room_name': 'Welcome Center 206', 'capacity': 15}, {'id': 9, 'room_name': 'Welcome Center 210', 'capacity': 20}, {'id': 10, 'room_name': '9', 'capacity': 20}, {'id': 11, 'room_name': '9', 'capacity': 20}]" in captured.out
    print(f'\n{captured.out}')
def test_stomprtest(capsys,auth_token,monkeypatch):
    ts = int(time.time())

    rand_min = (ts % 44) + 1
    rand_day = (ts % 28) + 1
    rand_month = (ts % 12) + 1
    rand_year = 2030 + (ts % 20)  # 2030-2049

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
    print(f'\n{captured.out}')
    inputs = iter([
        start_time,  # start_time
        end_time,  # end_time
        '4'  # room_id
    ])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    bookroom(auth_token)
    captured = capsys.readouterr()
    assert "400" in captured.out
    print(f'\n{captured.out}')
    getbookings(auth_token)



if __name__ == '__main__':
    pytest.main([__file__, '-v', '-s'])
