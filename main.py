import requests
import json
from dotenv import load_dotenv
import os
import datetime as dt
# Load variables from .env file
load_dotenv()
QUERY = str(input("how much u did the exercise: "))
WEIGHT= 66
HEIGHT=165
AGE=23

exercise_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
header = {
    # 'Content-Type': 'application/json',
    "x-app-id":os.getenv("appid"),
    "x-app-key":os.getenv("api")
}
exercise_params ={
    "query": QUERY,
    "weight_kg":WEIGHT,
    "height_cm":HEIGHT,
    "age":AGE,
}
response = requests.post(url=exercise_endpoint, json=exercise_params,headers=header)
result = response.json()
print(json.dumps(response.json(), indent=4))

exercise = result["exercises"][0]["name"]
duration = result["exercises"][0]["duration_min"]



# adding the row in sheet
sheety_endpoint = "https://api.sheety.co/d9eda3eb3a344ca34b3cfc20d6d9246b/fromScratch/sheet1"


todays_Date = dt.datetime.now().date().strftime("%d%m%Y")
now_Time = dt.datetime.now().strftime("%X")
print(now_Time)
token = "asdfkasdlfkja236842398asdlkfj"
sheety_header = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}
for exercise in result["exercises"]:
    sheet_inputs = {
        "sheet1": {
            "date": todays_Date,
            "time": now_Time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }
    # i did 15 pushups for 10 minutes
    sheety_response = requests.post(url=sheety_endpoint,json=sheet_inputs,headers=sheety_header)
    print(sheety_response.status_code)
    print(sheety_response.text)

