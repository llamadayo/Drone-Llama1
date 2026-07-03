import os


DEFAULT_CONNECTION_STRING = "/dev/serial0"
DEFAULT_BAUD = 57600


def get_connection_string(default=DEFAULT_CONNECTION_STRING):
    return os.environ.get("DRONE_LLAMA_CONNECTION", default)


def get_baud(default=DEFAULT_BAUD):
    return int(os.environ.get("DRONE_LLAMA_BAUD", default))


def get_firebase_credentials_path(default="./pixhawk4-h380-firebase-adminsdk-kdncz-7e81038800.json"):
    return os.environ.get("DRONE_LLAMA_FIREBASE_CREDENTIALS", default)

