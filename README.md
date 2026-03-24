# 🎯 Jetson Orin Nano Pan-Tilt Tracker (Real-Time AI Tracking)

Sistema embarcado de rastreamento de pessoas em tempo real utilizando visão computacional acelerada por GPU e controle físico de servos (pan-tilt).

---

## 🧠 Visão Geral

Este projeto integra:

* Inferência em tempo real (GPU NVIDIA)
* Controle físico via GPIO (PWM)
* Rastreamento automático de pessoas
* Execução isolada via Docker

Fluxo do sistema:

```
Câmera CSI → DetectNet (GPU) → Centro do alvo → Controle PWM → Servo Pan/Tilt
```

---

## 🚀 Demo

> Adicione aqui um GIF ou vídeo curto (isso faz MUITA diferença)

---

## ⚙️ Hardware Utilizado

* NVIDIA Jetson Orin Nano
* 2x Servo SG90
* Fonte externa 5V (obrigatório)
* Câmera CSI

---

## 🔌 Arquitetura do Sistema

```
+---------------------+
|     Jetson Nano     |
|                     |
|  DetectNet (GPU)    |
|         ↓           |
|   Controle lógico   |
|         ↓           |
|   GPIO PWM Output   |
+---------+-----------+
          |
     +----+----+
     | Servos  |
     | PanTilt |
     +---------+
```

---

## ⚠️ Limitações IMPORTANTES

* PWM via GPIO no Docker pode ser instável
* Nem todas carrier boards são compatíveis
* Servos NÃO devem ser alimentados pela Jetson

---

## 🐳 Execução (Passo a passo real)

### 1. Liberar display

```bash
xhost +
```

### 2. Subir container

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

### 3. Rodar sistema

```bash
cd /home/ecolab/jetson-pantilt-tracker
python3 src/pantilt.py csi://0 display://0
```

---

## 🧪 Teste de servo

```bash
python3 scripts/test_servo.py
```

---

## 🧠 Lógica do Sistema

* Detecta pessoas
* Calcula posição no frame
* Ajusta servo proporcionalmente

---

## ⚠️ Problemas Comuns

### Câmera não funciona

```bash
sudo systemctl restart nvargus-daemon
```

### GPIO não funciona

* Use `--privileged`
* Verifique Jetson.GPIO

### Servo não mexe

* Fonte externa
* GND comum
* PWM correto

---

## 📌 Roadmap

* [ ] PID control
* [ ] Multi tracking
* [ ] Arduino integração
* [ ] PCA9685 driver

---

## 👨‍💻 Autor

Lucas Silvestre

---

## 💡 Observação

Projeto demonstra integração real entre IA + hardware + Docker.

