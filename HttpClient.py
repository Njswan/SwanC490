import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()
MY_SPASS=os.getenv("SPASS")
MY_SLOIGN=os.getenv("SLOGIN")
MY_SURLOGIN=os.getenv("SURLOGIN")
MY_SURLAVAILABLE=os.getenv("SURLAVAILABLE")
def login():
    print("LOGIN")
    result = requests.post(
        url=MY_SURLOGIN,
        json={"email":MY_SLOIGN,"password":MY_SPASS}
    )
    if result.status_code==200:
        response=json.loads(result.content)
        token=response["token"]
        print("Login Successful")
        print(token)
        return(token)
    else:
        print(result.status_code)
        print("Login Failed")
def gmr(token):
    print("gmr")
    print(token)
    result = requests.get(
        url=MY_SURLAVAILABLE,
        headers={"Authorization": f"Bearer {token}"}
        ##need to split token into access and refresh and pass those specific strings and it works

    )
    if result.status_code==200:
        response=json.loads(result.content)
        print(response)
    else:
        print(result.status_code)
        print("TOKEN AUTH FAILED")
def main():
    token=login()
    if token:
        gmr(token)
if __name__ == "__main__":
    print("SCRIPT STARTED")
    main()
