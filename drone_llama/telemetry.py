TO_DEGREES = 57.2957795


def gps_fix_label(fix_type):
    if fix_type == 2:
        return "2D fix"
    if fix_type == 3:
        return "3D fix"
    return "No"


def vehicle_snapshot(vehicle):
    attitude = {
        "pitch": vehicle.attitude.pitch * TO_DEGREES,
        "roll": vehicle.attitude.roll * TO_DEGREES,
        "yaw": vehicle.attitude.yaw * TO_DEGREES,
    }
    location_global_frame = {
        "lon": vehicle.location.global_frame.lon,
        "lat": vehicle.location.global_frame.lat,
        "alt": vehicle.location.global_frame.alt,
    }

    return {
        "gps_visible": vehicle.gps_0.satellites_visible,
        "mode": vehicle.mode.name,
        "battery_voltage": vehicle.battery.voltage,
        "battery_level": vehicle.battery.level,
        "is_armable": vehicle.is_armable,
        "armed": vehicle.armed,
        "last_heartbeat": vehicle.last_heartbeat,
        "system_status": vehicle.system_status.state,
        "velocity": vehicle.velocity,
        "ekf_ok": vehicle.ekf_ok,
        "heading": vehicle.heading,
        "airspeed": vehicle.airspeed,
        "groundspeed": vehicle.groundspeed,
        "vehicle_version": str(vehicle.version).split(":")[1],
        "gps_fix_type": gps_fix_label(vehicle.gps_0.fix_type),
        "location_global_frame": location_global_frame,
        "vehicle_attitude": attitude,
    }


def changed_fields(previous, current):
    return {
        key: current[key]
        for key in previous.keys()
        if previous.get(key) != current.get(key)
    }
