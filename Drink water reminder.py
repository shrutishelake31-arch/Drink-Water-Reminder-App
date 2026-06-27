import time
from datetime import datetime
from plyer import notification

print("=" * 40)
print("💧 Water Reminder App Started")
print("Press Ctrl + C to stop.")
print("=" * 40)

# Reminder interval (in minutes)
interval = 60

try:
    while True:
        current_time = datetime.now().strftime("%I:%M %p")

        print(f"\n⏰ {current_time}")
        print("💦 Time to drink some water!")

        notification.notify(
            title="💧 Stay Hydrated!",
            message="Take a sip of water and stay healthy. 😊",
            app_name="Water Reminder",
            timeout=10
        )

        time.sleep(interval * 60)

except KeyboardInterrupt:
    print("\n👋 Water Reminder Stopped. Stay Healthy!")
