import time


def laser_ping(pin=11, samples=1, sample_delay=0.2, timeout=0.03):
    import RPi.GPIO as GPIO

    GPIO.setmode(GPIO.BOARD)
    distances = []
    try:
        for _ in range(samples):
            distances.append(_read_single_ping(GPIO, pin, timeout))
            if sample_delay:
                time.sleep(sample_delay)
    finally:
        GPIO.cleanup()

    return min(distances)


def _read_single_ping(GPIO, pin, timeout):
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, False)
    time.sleep(0.000002)
    GPIO.output(pin, True)
    time.sleep(0.000005)
    GPIO.output(pin, False)
    GPIO.setup(pin, GPIO.IN)

    start_wait = time.time()
    start_time = start_wait
    while GPIO.input(pin) == 0:
        if time.time() - start_wait > timeout:
            raise RuntimeError("Timed out waiting for laser ping start")
        start_time = time.time()

    end_time = start_time
    while GPIO.input(pin) == 1:
        if time.time() - start_time > timeout:
            raise RuntimeError("Timed out waiting for laser ping end")
        end_time = time.time()

    duration = end_time - start_time
    return duration * 34000 / 2


def laserPing():
    """Backward-compatible name used by older scripts."""
    return laser_ping()
