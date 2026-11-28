from configs import Config
from base64 import standard_b64encode, standard_b64decode


def str_to_b64(__str: str) -> str:
    str_bytes = __str.encode('ascii')
    bytes_b64 = standard_b64encode(str_bytes)
    b64 = bytes_b64.decode('ascii')
    return b64


def b64_to_str(b64: str) -> str:
    bytes_b64 = b64.encode('ascii')
    bytes_str = standard_b64decode(bytes_b64)
    __str = bytes_str.decode('ascii')
    return __str

def make_payload(file_id: str) -> str:
    return f"{Config.LINK_PREFIX}_{str_to_b64(file_id)}"


def parse_payload(payload: str):
    try:
        data = payload.rsplit("_", 1)[-1]
        try:
            return int(b64_to_str(data).split("_")[-1])
        except Exception:
            return int(data)
    except Exception:
        return None
