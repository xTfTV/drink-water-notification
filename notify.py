from mac_notifications import client
from datetime import datetime, timedelta
import time

def get_delay():
    now = datetime.now()
    minutes_until_next_notification = 15 - (now.minute % 15)
    next_time = now + timedelta(minutes=minutes_until_next_notification)
    next_time = next_time.replace(second=0, microsecond=0)

    return next_time - now, next_time

def send_test_notification():
    current_time = datetime.now().strftime('%I:%M')

    client.create_notification(
        title="Drink Water",
        subtitle="Time for 15 min water break!!",
        text=f"It is currently: {current_time}",
        icon="💧",
        sound="Glass",
        action_button_str="Drank"


    )
    print(datetime.now().strftime("%I:%M"))


if __name__ == "__main__":
    while True:
        delay, next_time = get_delay()

        print(f"Next reminder at {next_time.strftime('%I:%M')}")
        time.sleep(delay.total_seconds())

        send_test_notification()
