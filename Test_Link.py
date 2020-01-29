from dronekit import connect
v = connect('/dev/serial0', wait_ready=True, baud=57600)

v.close()
