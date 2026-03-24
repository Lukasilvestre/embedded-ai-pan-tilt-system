from jetson_utils import videoSource

cam = videoSource("csi://0")

while True:
    img = cam.Capture()
    if img is None:
        continue
