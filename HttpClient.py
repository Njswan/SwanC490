from time import strftime
import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()
MY_SPASS=os.getenv("SPASS")
MY_SLOIGN=os.getenv("SLOGIN")
MY_SURLOGIN=os.getenv("SURLOGIN")
MY_SURLAVAILABLE=os.getenv("SURLAVAILABLE")
MY_SURLBOOK=os.getenv("SURLBOOK")
MY_SURLLIST=os.getenv("SURLLIST")
MY_SURLCANCEL=os.getenv("SURLCANCEL")
def login():
    print("LOGIN")
    result = requests.post(
        url=MY_SURLOGIN,
        json={"email":MY_SLOIGN,"password":MY_SPASS}
    )
    if result.status_code==200:
        print(result.status_code)
        response=json.loads(result.content)
        token=response["token"]
        print("Login Successful")
        i = str(token)
        token = i.split(",")
        accessToken = token[1].removeprefix(" 'access': '")
        accessToken = accessToken.removesuffix("'}")
        if accessToken:
            print("Token Successfully generated")
        return accessToken
    else:
        print(result.status_code)
        print("Login Failed")
def getmeetingrooms(accessToken):
    print("gmr")
    result = requests.get(
        url=MY_SURLAVAILABLE,
        headers={"Authorization": f"Bearer {accessToken}"}

    )
    if result.status_code==200:
        print(result.status_code)
        response=json.loads(result.content)
        print(response)
    else:
        print(result.status_code)
        print("TOKEN AUTH FAILED")
def bookroom(accessToken):
    start_time = input("Please enter start time in the python strftime format IE 2026-02-05 11:00 AM:")
    end_time = input("Please enter end time in the python strftime format IE 2026-02-05 11:00 AM:")
    room_id = input("please enter room ID:")

    url = f"{MY_SURLBOOK}/{room_id}/book/"
    print(url)
    result = requests.post(
        url=url,
        headers={"Authorization": f"Bearer {accessToken}"},
        json={"id":room_id,"start_time": start_time, "end_time": end_time}

    )
    if result.status_code==201:
        print("meeting creation success")
        print(result.status_code)
    else:
        print("FAILURE")
        print(result.status_code)

def getbookings(accessToken):
    print("Getting bookings from server:")
    result = requests.get(
        url=MY_SURLLIST,
        headers={"Authorization": f"Bearer {accessToken}"},
        ##need to split token into access and refresh and pass those specific strings and it works

    )
    if result.status_code==200:
        response=json.loads(result.content)
        print(result.status_code)
        print(response)
    else:
        print(result.status_code)
        print("TOKEN AUTH FAILED, UNABLE TO RETRIEVE BOOKINGS, PLEASE CONTACT SYTEM ADMIN.")
def delmeeting(accessToken):
    print("Delete meeting")
    meeting_id = input("please enter meeting ID:")
    url = f"{MY_SURLCANCEL}/{meeting_id}/cancel-booking/"
    result = requests.delete(
        url=url,
        headers={"Authorization": f"Bearer {accessToken}"},
        json={"id":meeting_id}
    )
    if result.status_code==204:
        print(result.status_code)
        getbookings(accessToken)
        print("Successful deletion")
    else:
        print("Failure :(",result.status_code)
def main():
    accessToken=login()
    if accessToken:
        #getmeetingrooms(accessToken)
        #bookroom(accessToken)
        getbookings(accessToken)
        #bookroom(accessToken)
        delmeeting(accessToken)
if __name__ == "__main__":
    print("SCRIPT STARTED")
    main()
