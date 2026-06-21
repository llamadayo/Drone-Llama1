# Drone-Llama1

### Store codes which had been tested on Drone - Llama1

---

## Llama1 Spec.
|Fly Controller| Firmware | Companion Computer | Camera | Connecting | Misc. | 
|--------------|----------|----|-|-|-|
| Pixhawk 4 | ArduCopter 4.0.0 | Raspberry Pi 4 | Pi Camera 2.1 | UART@57600 baud / USB@115200 baud| Intel NCS2 |

--- 

## Linking Flight Controller 
| Interface | Raspbian_Mount | Baud rate |
|-----------|----------------|-----------|
| GPIO | /dev/serial0 | 57600 |
| USB | /dev/ttyACM0 | 115200 |

can also link via tcp/udp 

---

## Testing
Test the link to flight Controller with DroneKit
* [Test_Link.py](./Test_Link.py)

Send MavLink packet to set attitude  
* [attitude_test.py](./attitude_test.py)

Shared DroneKit, sensor, and telemetry helpers live in [drone_llama](./drone_llama).

Optional environment variables:

| Name | Default | Purpose |
|------|---------|---------|
| `DRONE_LLAMA_CONNECTION` | `/dev/serial0` | DroneKit connection string |
| `DRONE_LLAMA_BAUD` | `57600` | Serial baud rate |
| `DRONE_LLAMA_FIREBASE_CREDENTIALS` | `./pixhawk4-h380-firebase-adminsdk-kdncz-7e81038800.json` | Firebase service account JSON path |

---

## Simple_DashBoard  
Get information from Fly Controller and update to Firebase
* [Demo.py](./Simple_DashBoard/Demo.py)

The simple dashboard repo.  
* [GCS_Dark](https://github.com/cabao/GCS_Dark)

![Main_DashBoard](./Simple_DashBoard/Simple_DB_Main.png)  
![StreetView](./Simple_DashBoard/Simple_DB_SV.png)  


---

## Simple_Drone_Tracking

* [face_recognition_ROI.py](./Simple_Drone_Tracking/face_recognition_ROI.py) : Modify the example in OpenModelZoo, recognize face and calculate the size of ROI to make a decision of moving the drone forward or backward (via setting attitude of the vehicle)  

![Demo](./Simple_Drone_Tracking/demo.png)  
