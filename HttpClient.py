import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()
MY_SPASS = os.getenv("SPASS")
MY_SLOIGN = os.getenv("SLOGIN")
MY_SURLOGIN = os.getenv("SURLOGIN")
MY_SURLAVAILABLE = os.getenv("SURLAVAILABLE")


def login():
    result = requests.post(
        url=MY_SURLOGIN, json={"email": MY_SLOIGN, "password": MY_SPASS}
    )
    if result.status_code == 200:
        response = json.loads(result.content)
        token = response["token"]
        return token
    else:
        print(result.status_code)


def gmr(token):
    result = requests.get(
        url=MY_SURLAVAILABLE, headers={"Authorization": f"Bearer {token}"}
    )
    if result.status_code == 200:
        response = json.loads(result.content)
        print(response)
    else:
        print(result.status_code)


def main():
    token = login()
    if token:
        gmr(token)


if __name__ == "__main__":
    print("SCRIPT STARTED")
    main()
