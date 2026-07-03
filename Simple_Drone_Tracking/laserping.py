import sys
import time
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from drone_llama.sensors import laserPing, laser_ping


def main():
    while True:
        distance = laser_ping(samples=6)
        print(distance, "cm")
        time.sleep(0.2)


if __name__ == "__main__":
    main()
