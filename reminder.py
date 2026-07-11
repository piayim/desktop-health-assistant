import time
import random
from plyer import notification

print("I will be watching over you in the background. Stay healthy!")
ALERT_INTERVAL_SECONDS = 3600

HEALTH_MESSAGES = [
    "Time to hydrate! Grab a large glass of water.",
    "Eyes feeling tired? Look away from the screen at something 20 feet away.",
    "Stretch your body! Roll your shoulders back and sit up straight.",
    "Take a moment for a deep breath... Inhale... Exhale...",
    "Great work today! Take a small break, you've earned it. How about some tea?",
    "Stand up for a minute. Your back will thank you!"
]


while True:
    time.sleep(ALERT_INTERVAL_SECONDS)
    current_message = random.choice(HEALTH_MESSAGES)
    
    notification.notify(
        title="🔔 Health Reminder",
        message=current_message,
        app_name="AI Health Assistant",
        timeout=7
    )