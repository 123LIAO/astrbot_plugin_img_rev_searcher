import time

class GoogleConfig:
    def __init__(self, config_dict=None):
        self._config = config_dict or {}
        if 'cookie_update_time' not in self._config:
            self._config['cookie_update_time'] = 0
        if 'cookie_expire_hours' not in self._config:
            self._config['cookie_expire_hours'] = 24

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value

    def is_cookie_expired(self) -> bool:
        update_time = self._config.get('cookie_update_time', 0)
        expire_hours = self._config.get('cookie_expire_hours', 24)
        if update_time == 0:
            return True
        return (time.time() - update_time) > (expire_hours * 3600)

    @staticmethod
    def cookie_string_to_dict(cookie_str: str) -> dict:
        if not cookie_str:
            return {}
        cookie_dict = {}
        for item in cookie_str.split(';'):
            if '=' in item:
                key, value = item.strip().split('=', 1)
                cookie_dict[key] = value
        return cookie_dict
