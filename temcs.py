import requests
import time
import os
from datetime import datetime
from iptcinfo3 import IPTCInfo

print("TEMCS Version 0.2.0 by ExperiencersInternational, https://github.com/ExperiencersInternational/temcs.")
print("Insert camera ID below from Traffic England website:")
cameraID = input().strip()

# not perfect but wanted to get an updated version out, seems to create 2 copies of each photo and I don't know why.

folder = "Cameras"
os.makedirs(folder, exist_ok=True)
camerafolder = os.path.join(folder, cameraID)
os.makedirs(camerafolder, exist_ok=True)

while True:
	try:
		# Insert code for downloading images
		filename = "CAM_" + cameraID + "_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"
		image = requests.get("https://public.highwaystrafficcameras.co.uk/cctvpublicaccess/images/" + cameraID + ".jpg")
		if image.status_code == 200:
			# Download Image
			with open(os.path.join(camerafolder, filename), "wb") as f:
				f.write(image.content)
			info = IPTCInfo(os.path.join(camerafolder, filename), force=True)
			info['copyright notice'] = "© " + datetime.now().strftime("%Y") + " Crown Copyright"
			info['originating program'] = "TEMCS 0.2.0"
			info.save()
			print(filename + " saved to device.")
		else:
			print("Image failed to download")
	
	except Exception as e:
		print(f"Error: {e}")
	time.sleep(60)