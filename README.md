# 🎯 Embedded AI Pan-Tilt Tracking System

> Real-time person tracking system using GPU-accelerated computer vision and servo-based pan-tilt actuation on NVIDIA Jetson Orin Nano — with a fully 3D-printed mechanical mount.

⚠️ *Functional prototype under continuous development.*

---

## 📸 Demo

<!-- Add GIF or image here -->
![Demo placeholder](assets/demo.gif)

---

## 🧠 Overview

This project implements a complete **embedded AI pipeline** that combines:

- Real-time object detection (DetectNet / SSD-MobileNet) with GPU acceleration
- Physical pan-tilt actuation via servo motors
- A custom 3D-printed 2-axis mechanical mount designed for the Raspberry Pi Camera Module
- Low-level hardware control via GPIO/PWM on the Jetson Orin Nano
- Containerized deployment with Docker

The result is a self-contained radar-style tracking system capable of following detected persons in real time.

---

## ⚙️ System Architecture
```
Camera (CSI)
     ↓
DetectNet (GPU Inference — Jetson Orin Nano)
     ↓
Target Position (x, y)
     ↓
Control Logic (Deadzone / PID — planned)
     ↓
PWM Signal (GPIO)
     ↓
Pan-Tilt Servos (SG90 × 2)
     ↓
3D-Printed Pan-Tilt Mount
```

---

## 🛠️ Hardware

| Component | Details |
|---|---|
| SBC | NVIDIA Jetson Orin Nano |
| Camera | CSI Camera Module (Raspberry Pi v2/v3 compatible) |
| Servos | 2× TowerPro SG90 |
| Power | External 5V supply (required for servos) |
| Mount | Custom 3D-printed pan-tilt bracket (see `/models`) |

### 🔌 Wiring

> ⚠️ Always use an **external 5V power supply** for the servos. Share GND between the Jetson and the power source.

See full wiring diagram: [`docs/wiring.png`](docs/wiring.png)

---

## 🖨️ 3D-Printed Pan-Tilt Mount

The mechanical mount was designed specifically for this project, optimized for FDM printing with integrated cable management and structural rigidity. It consists of **3 parts**:

### Part 1 — Main Base (Pan Axis)

The fixed base that houses the first SG90 servo, controlling horizontal rotation (**Pan**). The servo is mounted vertically with its shaft pointing upward.

- Servo cavity: 23.6 × 12.8 × 29.0 mm (0.3 mm clearance per side)
- M2 clearance holes for servo mounting tabs
- M3 countersunk holes (×4) for surface mounting
- Integrated rear cable slot for pan servo wire routing

### Part 2 — Reinforced U-Arm (Tilt Axis)

The intermediate link connecting the pan axis to the tilt axis. Attaches to the pan servo horn and houses the second SG90 servo for vertical rotation (**Tilt**).

- Pan servo connection: 4.8 mm diameter × 3.5 mm depth press-fit hub + M2 retention screw
- Horizontal servo housing for tilt axis
- Passive pivot pin hole (3.0 mm) on the opposite arm
- Internal cable routing channels for servo wires and flat camera ribbon

### Part 3 — Camera Case

Lightweight enclosure for the Raspberry Pi Camera Module (v2/v3), forming the final moving element of the assembly.

- PCB fit: 25 × 24 mm board
- M2 mounting holes at 21.0 × 12.5 mm pattern
- Press-fit hub (4.8 mm × 3.5 mm) for tilt servo horn connection
- M2 retention screw hole

> 📁 STL files and print-ready models are in the [`/models`](hardware/stl_v2/) directory.

---

## 🚀 Features

- [x] Real-time person detection via GPU inference
- [x] Automatic camera tracking
- [x] Servo-based 2-axis pan-tilt control
- [x] 3D-printed mechanical mount with cable management
- [x] Modular test structure
- [x] Docker-based execution
- [ ] PID control loop *(planned)*
- [ ] Motion smoothing *(planned)*
- [ ] Multi-object prioritization *(planned)*

---

## 🐳 Running the System

### 1. Enable display access
```bash
xhost +
```

### 2. Run the Docker container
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

### 3. Run the tracking system
```bash
cd /home/ecolab/embedded-ai-pan-tilt-system
python3 src/pantilt.py csi://0 display://0
```

---

## 🧪 Tests
```bash
# Servo actuation test
python3 tests/test_servo.py

# Camera capture test
python3 tests/test_camera.py

# DetectNet inference test
python3 tests/test_detectnet.py
```

---

## 🧠 Control Strategy

| Feature | Status |
|---|---|
| Deadzone-based tracking | ✅ Implemented |
| Incremental PWM adjustment | ✅ Implemented |
| PID control loop | 🔄 Planned |
| Motion smoothing | 🔄 Planned |
| Multi-object prioritization | 🔄 Planned |

---

## ⚠️ Known Issues & Fixes

**GPIO inside Docker**
- Requires `--privileged` flag
- Requires `/dev/mem` device access

**Camera not detected**
```bash
sudo systemctl restart nvargus-daemon
```

**Servo not moving**
- Check external 5V power supply
- Ensure shared GND between Jetson and supply
- Verify correct GPIO pin mapping

---

## 📁 Project Structure
```
.
├── src/          # Main application
├── tests/        # Isolated component tests
├── models/       # 3D-printed STL files
├── docs/         # Wiring diagrams and documentation
└── assets/       # Demo media
```

---

## 🔭 Future Work

- [ ] Multi-object tracking
- [ ] External PWM driver (PCA9685)
- [ ] Microcontroller integration (Arduino/ESP32)
- [ ] Web-based control interface
- [ ] PID-tuned control system

---

## 🧩 Engineering Notes

This project explores real-world embedded AI system challenges:

- GPU inference constraints on edge hardware
- Hardware-software integration across abstraction layers
- Timing and control precision for real-time actuation
- Containerized hardware access (GPIO inside Docker)
- Mechanical design for printability and cable management

---

## 👨‍💻 Author

**Lucas Silvestre**  
Embedded AI 

---

## 📄 License

<!-- Add your license here -->
