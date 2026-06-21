import math
import time

from dronekit import connect
from pymavlink import mavutil

from .config import get_baud, get_connection_string


def connect_vehicle(connection_string=None, baud=None, wait_ready=True):
    connection_string = connection_string or get_connection_string()
    baud = baud or get_baud()
    print("Connecting to vehicle on: %s" % connection_string)
    return connect(connection_string, wait_ready=wait_ready, baud=baud)


def to_quaternion(roll=0.0, pitch=0.0, yaw=0.0):
    """Convert Euler angles in degrees to a MAVLink quaternion."""
    t0 = math.cos(math.radians(yaw * 0.5))
    t1 = math.sin(math.radians(yaw * 0.5))
    t2 = math.cos(math.radians(roll * 0.5))
    t3 = math.sin(math.radians(roll * 0.5))
    t4 = math.cos(math.radians(pitch * 0.5))
    t5 = math.sin(math.radians(pitch * 0.5))

    w = t0 * t2 * t4 + t1 * t3 * t5
    x = t0 * t3 * t4 - t1 * t2 * t5
    y = t0 * t2 * t5 + t1 * t3 * t4
    z = t1 * t2 * t4 - t0 * t3 * t5

    return [w, x, y, z]


def send_attitude_target(
    vehicle,
    roll_angle=0.0,
    pitch_angle=0.0,
    yaw_angle=None,
    yaw_rate=0.0,
    use_yaw_rate=False,
    thrust=0.5,
):
    if yaw_angle is None:
        yaw_angle = vehicle.attitude.yaw

    msg = vehicle.message_factory.set_attitude_target_encode(
        0,
        1,
        1,
        0b00000000 if use_yaw_rate else 0b00000100,
        to_quaternion(roll_angle, pitch_angle, yaw_angle),
        0,
        0,
        math.radians(yaw_rate),
        thrust,
    )
    vehicle.send_mavlink(msg)


def set_attitude(
    vehicle,
    roll_angle=0.0,
    pitch_angle=0.0,
    yaw_angle=None,
    yaw_rate=0.0,
    use_yaw_rate=False,
    thrust=0.5,
    duration=0,
):
    send_attitude_target(
        vehicle,
        roll_angle,
        pitch_angle,
        yaw_angle,
        yaw_rate,
        use_yaw_rate,
        thrust,
    )
    start = time.time()
    while time.time() - start < duration:
        send_attitude_target(
            vehicle,
            roll_angle,
            pitch_angle,
            yaw_angle,
            yaw_rate,
            use_yaw_rate,
            thrust,
        )
        time.sleep(0.1)

    send_attitude_target(vehicle, 0, 0, 0, 0, True, thrust)


def condition_yaw(vehicle, heading, relative=False, direction=1, yaw_speed=10):
    is_relative = 1 if relative else 0
    msg = vehicle.message_factory.command_long_encode(
        0,
        0,
        mavutil.mavlink.MAV_CMD_CONDITION_YAW,
        0,
        heading,
        yaw_speed,
        direction,
        is_relative,
        0,
        0,
        0,
    )
    vehicle.send_mavlink(msg)


def set_mode_until(vehicle, mode_name, sleep_seconds=0.2):
    while vehicle.mode.name != mode_name:
        vehicle.mode = mode_name
        time.sleep(sleep_seconds)

