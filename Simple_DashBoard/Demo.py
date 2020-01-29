import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
import time
cred = credentials.Certificate('./pixhawk4-h380-firebase-adminsdk-kdncz-7e81038800.json')
firebase_admin.initialize_app(cred)

db = firestore.client()


import dronekit
from dronekit import connect
vehicle = connect("/dev/serial0", wait_ready=True, baud=57600)

vehicle_version = str(vehicle.version).split(':')[1]
TO_DEGREES = 57.2957795
pitch = vehicle.attitude.pitch * TO_DEGREES
roll = vehicle.attitude.roll * TO_DEGREES
yaw = vehicle.attitude.yaw * TO_DEGREES
vehicle_attitude = {
    'pitch': pitch,
    'roll': roll,
    'yaw': yaw
}

# cmds = vehicle.commands
# cmds.download()
# cmds.wait_ready()

# home = vehicle.home_location

#vehicle_home = {
#    'lon': home.lon,
#    'lat': home.lat,
#    'alt': home.alt
#}

location_global_frame = {
    'lon': vehicle.location.global_frame.lon,
    'lat': vehicle.location.global_frame.lat,
    'alt': vehicle.location.global_frame.alt
}

if vehicle.gps_0.fix_type == 2:
    gps_fix_type = '2D fix'
elif vehicle.gps_0.fix_type == 3:
    gps_fix_type = '3D fix'
else:
    gps_fix_type = 'No'
                    
doc = {
    'gps_visible': vehicle.gps_0.satellites_visible,
    'mode': vehicle.mode.name,
    'battery_voltage': vehicle.battery.voltage,
    'battery_level': vehicle.battery.level,
    'is_armable': vehicle.is_armable,
    'armed': vehicle.armed,
    'last_heartbeat': vehicle.last_heartbeat,
    'system_status': vehicle.system_status.state,
    'velocity': vehicle.velocity,
    'ekf_ok': vehicle.ekf_ok,
    'heading': vehicle.heading,
    'airspeed': vehicle.airspeed,
    'groundspeed': vehicle.groundspeed,
                                                                
    'vehicle_version': vehicle_version,
    'gps_fix_type': gps_fix_type,
#    'vehicle_home': vehicle_home,
                                                                          
    'location_global_frame': location_global_frame,
    'vehicle_attitude': vehicle_attitude
}

doc_ref = db.collection("QUAD").document("H380-Pi")
# Init 
doc_ref.set(doc)

ama = 0
while ama < 100:
    pitch = vehicle.attitude.pitch * TO_DEGREES
    roll = vehicle.attitude.roll * TO_DEGREES
    yaw = vehicle.attitude.yaw * TO_DEGREES
    vehicle_attitude = {
        'pitch': pitch,
        'roll': roll,
        'yaw': yaw
    }
    location_global_frame = {
        'lon': vehicle.location.global_frame.lon,
        'lat': vehicle.location.global_frame.lat,
        'alt': vehicle.location.global_frame.alt
    }
    if vehicle.gps_0.fix_type == 2:
        gps_fix_type = '2D fix'
    elif vehicle.gps_0.fix_type == 3:
        gps_fix_type = '3D fix'
    else:
        gps_fix_type = 'No'
    
    _ = {
        'gps_visible': vehicle.gps_0.satellites_visible,
        'mode': vehicle.mode.name,
        'battery_voltage': vehicle.battery.voltage,
        'battery_level': vehicle.battery.level,
        'is_armable': vehicle.is_armable,
        'armed': vehicle.armed,
        'last_heartbeat': vehicle.last_heartbeat,
        'system_status': vehicle.system_status.state,
        'velocity': vehicle.velocity,
        'ekf_ok': vehicle.ekf_ok,
        'heading': vehicle.heading,
        'airspeed': vehicle.airspeed,
        'groundspeed': vehicle.groundspeed,
                                                                
        'vehicle_version': vehicle_version,
        'gps_fix_type': gps_fix_type,
#        'vehicle_home': vehicle_home,
                                                                          
        'location_global_frame': location_global_frame,
        'vehicle_attitude': vehicle_attitude
    }
    update_doc = {}
    for key in doc.keys():
        if (doc[key] != _[key]):
            update_doc[key] = _[key]

    doc_ref.update(update_doc)
    doc = _
    time.sleep(1)
    ama = ama + 1
# Close vehicle object before exiting script
vehicle.close()


print("Completed")
