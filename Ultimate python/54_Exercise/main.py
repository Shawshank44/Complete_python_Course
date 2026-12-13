# Drink water reminder
from winotify import Notification, audio
import time

toast = Notification(
	app_id="My App",
	title="Drink water notification",
	msg="Please drink the water",
	duration="long"
)

while True:
	toast.set_audio(audio.Mail,loop=False)
	toast.show()
	time.sleep(10)
