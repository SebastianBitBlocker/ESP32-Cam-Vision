# ESP32-Cam-Vision
This repository contains a project using a ESP32-CAM module for Object Identification with ML.


The project uses a [ESP32-CAM-MB Module](https://media.digikey.com/pdf/Data%20Sheets/DFRobot%20PDFs/DFR0602_Web.pdf) as a microcontroller able to record video to its embedded camera and stream it through the internet via WiFi module. The videostream is then captured and processed by a [YOLO (You Only Look Once)](https://docs.ultralytics.com/de/models/yoloe/) model.

# Installing
- Download repository
- Extract files
- Open repository
```console
cd path/to/folder 
```

## Create virtual environment
```console
python3 -m venv venv    
```

## Configure virtual environment
- For Linux users
  ```console
  .\venv\Scripts\activate.sh
  ```
- For Windows Users (PowerShell)
 ```console
  .\venv\Scripts\activate.ps1
 ```

Then inside venv install modules
```console
pip install -r ESP32-CAM-VISION/requirements.txt   
```console

## Set-Up ESP32-CAM
- Using Arduino IDE
Examples -> ESP32 -> Camera -> Camera Web Server

-- Configure Wifi SSID and Password in `CameraWebServerExample.ino`
-- Uncomment camera model on board_config.h
```
#define CAMERA_MODEL_AI_THINKER // Has PSRAM
```

## Configure Stream Quality
Join Camera IP using web browser, the IP Adress should be shown after upload code to ESP32, in the form `http://192.168.0.69/`.
Inside, configure quality of the stream on HD and Start Stream
![Config](Images/camConfig "Cam Stream Settings")

## Configure and Run Python Script
Inside ```objectDetection.py``` set your Camera IP Adress and then run the script as follows:
```console
python objectDetection.py 
```console

You should see now a window with Object recognition ! Have fun !
![detection](Images/detection"Object Recognition using YOLO")



