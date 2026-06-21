#!/usr/bin/env python
"""
Move the drone forward or backward based on the laser distance sensor.

This script keeps the original experiment behavior, but the reusable DroneKit
helpers now live in drone_llama.flight_control.
"""

from drone_llama.flight_control import connect_vehicle, set_attitude, set_mode_until
from drone_llama.sensors import laserPing


def main():
    vehicle = connect_vehicle()
    try:
        distance = laserPing()
        if distance >= 150.0:
            print("Move forward")
            set_attitude(vehicle, pitch_angle=-5, thrust=0.5, duration=3.21)
            set_mode_until(vehicle, "POSHOLD")
        else:
            print("Move backward")
            set_attitude(vehicle, pitch_angle=5, thrust=0.5, duration=3)
            set_mode_until(vehicle, "POSHOLD")

        print(vehicle.mode)
        input("test")
        vehicle.mode = "POSHOLD"
    finally:
        print("Close vehicle object")
        vehicle.close()

    print("Completed")


if __name__ == "__main__":
    main()

