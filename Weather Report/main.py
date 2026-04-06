import requests
import smtplib

MAIN_EMAIL = "Place Holder"
MY_PASSWORD = "Place Holder"
will_rain = False
OWM_url = "https://api.openweathermap.org/data/2.5/forecast"
OWM_api_key = "Place Holder"
OWM_parameter={
    "lat":31.5687578,
    "lon":74.3056875,
    "appid": OWM_api_key,
    "cnt":4,
}

def send_email(message_body):
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=MAIN_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MAIN_EMAIL,
            to_addrs="ayyantahirkhan@gmail.com",
            msg=f"Subject:Weather Report\n\n{message_body}"
            )

response = requests.get(url=OWM_url, params=OWM_parameter)
response.raise_for_status
data = response.json()["list"]

for i in data:
    if i["weather"][0]["id"] < 700:
        will_rain = True

if will_rain:
    send_email("It will rain today bring umbrella")
else:
    send_email("No need for umberlla it will not rain")