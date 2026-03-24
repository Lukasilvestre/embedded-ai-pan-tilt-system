# 🎯 Embedded AI Pan-Tilt Tracking System

Real-time person tracking system using GPU-accelerated computer vision and servo-based pan-tilt actuation on NVIDIA Jetson.

> ⚠️ This is a functional prototype under continuous development and optimization.

---

## 🧠 Overview

This project demonstrates a complete embedded AI pipeline integrating:

* Real-time object detection (DetectNet / SSD-Mobilenet)
* GPU acceleration on Jetson Orin Nano
* Physical actuation using servos (Pan-Tilt)
* Low-level hardware control via GPIO (PWM)
* Containerized deployment with Docker

---

## ⚙️ System Architecture

```
Camera (CSI)
     ↓
DetectNet (GPU inference)
     ↓
Target position (x, y)
     ↓
Control logic (tracking)
     ↓
PWM signal (GPIO)
     ↓
Pan-Tilt Servos
```

---

## 🚀 Features

* Real-time person detection
* Automatic camera tracking
* Servo-based pan-tilt control
* Modular test structure
* Docker-based execution

---

## ⚙️ Hardware

* NVIDIA Jetson Orin Nano
* 2x Servo SG90
* External 5V power supply (required)
* CSI Camera

---

## 🔌 Wiring

See: `docs/wiring.png`

⚠️ Important:

* Use external power for servos
* Share GND between Jetson and power source

---

## 🐳 Running the System

### 1. Enable display

```bash
xhost +
```

---

### 2. Run Docker container

```bash
sudo docker run -it \
--name jetson_container \
--net=host \
--runtime nvidia \
--privileged \
--ipc=host \
--device /dev/gpiochip0 \
--device /dev/gpiochip1 \
--device /dev/mem \
-e DISPLAY=$DISPLAY \
-v /tmp/.X11-unix:/tmp/.X11-unix \
-v /tmp/argus_socket:/tmp/argus_socket \
-v /home/ecolab:/home/ecolab \
jetson_gpio:latest
```

---

### 3. Run tracking system

```bash
cd /home/ecolab/embedded-ai-pan-tilt-system
python3 src/pantilt.py csi://0 display://0
```

---

## 🧪 Tests

### Servo test

```bash
python3 tests/test_servo.py
```

---

### Camera test

```bash
python3 tests/test_camera.py
```

---

### DetectNet test

```bash
python3 tests/test_detectnet.py
```

---

## 🧠 Control Strategy

Current implementation:

* Deadzone-based tracking
* Incremental PWM adjustment

Planned improvements:

* PID control
* Motion smoothing
* Multi-object prioritization

---

## ⚠️ Known Issues

### GPIO inside Docker

* Requires `--privileged`
* Requires `/dev/mem`

---

### Camera not detected

```bash
sudo systemctl restart nvargus-daemon
```

---

### Servo not moving

* Check external power supply
* Ensure shared GND
* Verify correct pin mapping

---

## 📁 Project Structure

```
src/      → main application
tests/    → isolated component tests
models/   → 3D printed parts
docs/     → diagrams and wiring
assets/   → demo media
```

---

## 🚧 Continuous Development

This project is actively being improved with focus on:

* Control system optimization (PID)
* Tracking robustness
* Real-time performance
* Hardware reliability improvements

---

## 🧠 Engineering Perspective

This project explores real-world embedded system challenges:

* GPU inference constraints
* Hardware-software integration
* Timing and control precision
* Containerized hardware access

---

## 📈 Future Work

* Multi-object tracking
* External PWM driver (PCA9685)
* Microcontroller integration (Arduino)
* Web-based control interface

---

## 👨‍💻 Author

Lucas Silvestre

---

## 💡 Notes

This project serves as a practical foundation for:

* Embedded AI systems
* Robotics applications
* Smart surveillance systems

