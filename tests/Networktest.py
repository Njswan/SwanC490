import requests
import os
from dotenv import load_dotenv

load_dotenv()
MY_SURLLIST = os.getenv("SURLLIST")
MY_SWEBSITE = os.getenv("SWEBSITE")


def test_serveronline():
    response = requests.get(MY_SWEBSITE)
    assert response.status_code == 200
    response = requests.get(MY_SURLLIST)
    assert response.status_code == 401
