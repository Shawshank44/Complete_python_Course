# Clear the clutter files program
import os

files = os.listdir("clutteredFolder")
for i, file in enumerate(files, start=1):
		if file.endswith(".jpg"):
			print(i,file)
			os.rename(f"clutteredFolder/{file}", f"clutteredFolder/{i}.jpg")

