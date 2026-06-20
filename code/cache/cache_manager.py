import hashlib
import json
import os

from config import Config


class CacheManager:

    def __init__(self):

        os.makedirs(
            Config.CACHE_DIR,
            exist_ok=True
        )

    def create_key(
        self,
        text
    ):

        return hashlib.md5(
            text.encode()
        ).hexdigest()

    def get(
        self,
        key
    ):

        path = (
            f"{Config.CACHE_DIR}/"
            f"{key}.json"
        )

        if not os.path.exists(path):

            return None

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def set(
        self,
        key,
        data
    ):

        path = (
            f"{Config.CACHE_DIR}/"
            f"{key}.json"
        )

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=2
            )