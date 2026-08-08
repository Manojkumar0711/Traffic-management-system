frames = {

    "Camera 1": None,
    "Camera 2": None,
    "Camera 3": None,
    "Camera 4": None

}


def set_frame(camera_id, frame):

    frames[camera_id] = frame


def get_frame(camera_id):

    return frames.get(camera_id)