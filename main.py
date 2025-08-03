import requests
from datetime import datetime
APP_ID = "3dbf6a3c"
APP_TOKEN = "50250bac48ee4e9319d8f8827782c8b1"

exercise_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
sheet_endpoint = "https://api.sheety.co/65624bbb9a0a05da284a1488fd4309b3/workout/sheet1"

User_name = "Jeevarathinam"
User_password = "jeeva@1930"

exercise_text = input("Tell me exercises you did: ")

headers = {
    "x-app-id": APP_ID,
    "x-app-key": APP_TOKEN
}
parameters = {
    "query": exercise_text,
    "gender": "Male",
    "weight_kg": 55,
    "height_cm": 172,
    "age": 19
}

response = requests.post(url=exercise_endpoint, json=parameters, headers=headers)
result = response.json()

today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "sheet1": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }
    print(sheet_inputs)
    # POST the workout data
    sheet_response = requests.post(sheet_endpoint, json=sheet_inputs, auth=(User_name, User_password))
    print("Response from Sheety POST:", sheet_response.text)

#  Now fetch the latest row to verify
get_response = requests.get(sheet_endpoint, auth=(User_name, User_password))
if get_response.status_code == 200:
    rows = get_response.json()["sheet1"]
    if rows:
        last_row = rows[-1]
        print("\nLatest entry in your Google Sheet:")
        for key, value in last_row.items():
            print(f"{key}: {value}")
    else:
        print(" No data found in the sheet.")
else:
    print(" Failed to fetch rows:", get_response.text)
