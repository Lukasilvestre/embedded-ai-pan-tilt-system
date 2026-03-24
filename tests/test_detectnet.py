from jetson_inference import detectNet
from jetson_utils import videoSource

net = detectNet("ssd-mobilenet-v2", threshold=0.5)
cam = videoSource("csi://0")

while True:
    img = cam.Capture()
    if img is None:
        continue
    net.Detect(img)
