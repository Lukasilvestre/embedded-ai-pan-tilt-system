import sys
import argparse
import Jetson.GPIO as GPIO
import time

from jetson_inference import detectNet
from jetson_utils import videoSource, videoOutput

# --- CONFIGURAÇÃO DOS SERVOS ---
PAN_PIN = 32
TILT_PIN = 33

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(PAN_PIN, GPIO.OUT)
GPIO.setup(TILT_PIN, GPIO.OUT)

pwm_pan = GPIO.PWM(PAN_PIN, 50)
pwm_tilt = GPIO.PWM(TILT_PIN, 50)

# Posição inicial (centro)
current_pan = 7.5
current_tilt = 7.5

pwm_pan.start(current_pan)
pwm_tilt.start(current_tilt)

# --- PARÂMETROS DE CONTROLE ---
DEADZONE = 40
K_PAN = 0.002
K_TILT = 0.002

def update_servos(target_center, img_width, img_height):
    global current_pan, current_tilt

    obj_x, obj_y = target_center

    img_center_x = img_width / 2
    img_center_y = img_height / 2

    error_x = obj_x - img_center_x
    error_y = obj_y - img_center_y

    # --- DEADZONE ---
    if abs(error_x) < DEADZONE:
        error_x = 0
    if abs(error_y) < DEADZONE:
        error_y = 0

    # --- CONTROLE PROPORCIONAL ---
    current_pan -= error_x * K_PAN
    current_tilt += error_y * K_TILT

    # --- LIMITES DE SEGURANÇA ---
    current_pan = max(4, min(11, current_pan))
    current_tilt = max(5, min(10, current_tilt))

    pwm_pan.ChangeDutyCycle(current_pan)
    pwm_tilt.ChangeDutyCycle(current_tilt)

# --- CONFIGURAÇÃO DETECTNET ---
parser = argparse.ArgumentParser(description="Pessoa Tracker Pan-Tilt")
parser.add_argument("input", type=str, default="csi://0")
parser.add_argument("output", type=str, default="")
args = parser.parse_known_args()[0]

net = detectNet("ssd-mobilenet-v2", threshold=0.5)
camera = videoSource(args.input, argv=sys.argv)
display = videoOutput(args.output, argv=sys.argv)

print("Iniciando rastreamento... Ctrl+C para sair.")

try:
    while True:
        img = camera.Capture()
        if img is None:
            continue

        detections = net.Detect(img)
        person_found = False

        for detection in detections:
            if detection.ClassID == 1:  # Pessoa
                update_servos(detection.Center, img.width, img.height)
                person_found = True
                break

        # --- SE NÃO ENCONTRAR, VOLTA PRO CENTRO (suave) ---
        if not person_found:
            current_pan += (7.5 - current_pan) * 0.01
            current_tilt += (7.5 - current_tilt) * 0.01

            pwm_pan.ChangeDutyCycle(current_pan)
            pwm_tilt.ChangeDutyCycle(current_tilt)

        display.Render(img)
        display.SetStatus("Pessoa Detectada" if person_found else "Procurando...")

        # 🔥 CRÍTICO: estabiliza loop (evita jitter)
        time.sleep(0.02)

        if not camera.IsStreaming() or not display.IsStreaming():
            break

finally:
    print("\nEncerrando e limpando GPIO...")
    pwm_pan.stop()
    pwm_tilt.stop()
    GPIO.cleanup()
