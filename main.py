import os
from time import sleep
import requests
from datetime import datetime
import smtplib

MY_EMAIL = "oksana.learns.python@gmail.com"
MY_APP_PASSWORD = os.environ.get("PASSWORD")

RECIPIENT_EMAIL = "nxlnvtst@gmail.com"

# https://www.latlong.net
MY_LAT = 2.5754
MY_LONG = 132.5749

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

# Check if your position is within +5 or -5 degrees of the ISS position.
def is_at_position():
    if -5 <= (iss_latitude - MY_LAT) <= 5 and -5 <= (iss_longitude - MY_LONG) <= 5:
        return True
    else:
        return False

def is_dark():
    if sunrise_pdt < time_now.hour < sunset_pdt:
        return False
    else:
        return True

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

# Convert time to PDT:
if sunset - 7 < 0:
    sunset_pdt = sunset - 7 + 24
else:
    sunset_pdt = sunset - 7

if sunrise - 7 < 0:
    sunrise_pdt = sunrise - 7 + 24
else:
    sunrise_pdt = sunrise - 7

time_now = datetime.now()

while True:
    if is_dark() and is_at_position():
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_APP_PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL,
                                to_addrs=RECIPIENT_EMAIL,
                                msg=f"Subject:ISS is here! \n\n{"You should be able to see ISS right now!"}")

        print("ISS is overhead! Email sent!")
    else:
        print("ISS can't be seen yet. Be patient.")

    sleep(60)