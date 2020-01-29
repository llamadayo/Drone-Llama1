# Drone-Llama1

### Store codes which had been tested on Drone - Llama1

---

## Llama1 Spec.
|Fly Controller| Firmware | Companion Computer | Camera | Connecting | Misc. | 
|--------------|----------|----|-|-|-|
| Pixhawk 4 | ArduCopter 4.0.0 | Raspberry Pi 4 | Pi Camera 2.1 | UART@57600 baud / USB@115200 baud| Intel NCS2 |

--- 

## Simple_Drone_Tracking

* [face_recognition_ROI.py](./Simple_Drone_Tracking/face_recognition_ROI.py) : Modify the example in OpenModelZoo, recognize face and calculate the size of ROI to make a decision of moving the drone forward or backward (via setting attitude of the vehicle)