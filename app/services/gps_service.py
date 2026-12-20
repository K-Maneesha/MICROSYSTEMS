
import math


MAX_GPS_ACCURACY = 50
MAX_OUTLET_DISTANCE = 100


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two GPS coordinates in metres.
    Uses the Haversine formula.
    """

    earth_radius = 6371000

    lat1 = math.radians(float(lat1))
    lon1 = math.radians(float(lon1))
    lat2 = math.radians(float(lat2))
    lon2 = math.radians(float(lon2))

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c


def verify_outlet_location(
    current_latitude,
    current_longitude,
    outlet_latitude,
    outlet_longitude,
    gps_accuracy
):
    if any(
        value is None
        for value in (
            current_latitude,
            current_longitude,
            outlet_latitude,
            outlet_longitude,
            gps_accuracy
        )
    ):
        return {
            "verified": False,
            "distance": None,
            "accuracy": gps_accuracy,
            "message": "GPS coordinates are unavailable."
        }

    try:
        current_latitude = float(current_latitude)
        current_longitude = float(current_longitude)
        outlet_latitude = float(outlet_latitude)
        outlet_longitude = float(outlet_longitude)
        gps_accuracy = float(gps_accuracy)

        if not all(math.isfinite(value) for value in (
            current_latitude,
            current_longitude,
            outlet_latitude,
            outlet_longitude,
            gps_accuracy
        )):
            raise ValueError("Invalid GPS values")

        if not (
            -90 <= current_latitude <= 90
            and -90 <= outlet_latitude <= 90
            and -180 <= current_longitude <= 180
            and -180 <= outlet_longitude <= 180
            and gps_accuracy >= 0
        ):
            raise ValueError("GPS values are outside valid ranges")

    except (TypeError, ValueError, OverflowError):
        return {
            "verified": False,
            "distance": None,
            "accuracy": gps_accuracy,
            "message": "Invalid GPS data."
        }

    distance = calculate_distance(
        current_latitude,
        current_longitude,
        outlet_latitude,
        outlet_longitude
    )

    verified = (
        gps_accuracy <= MAX_GPS_ACCURACY
        and distance <= MAX_OUTLET_DISTANCE
    )

    if gps_accuracy > MAX_GPS_ACCURACY:
        message = "GPS accuracy is too low."
    elif distance > MAX_OUTLET_DISTANCE:
        message = "You are too far from the registered outlet."
    else:
        message = "GPS verification successful."

    return {
        "verified": verified,
        "distance": round(distance, 2),
        "accuracy": gps_accuracy,
        "message": message
    }
