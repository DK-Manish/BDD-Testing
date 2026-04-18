import requests


class APIClient:
    def __init__(self, config):
        self.base_url = config["base_url"]
        self.headers = {
            "oun": config["oun"],
            "x-access-token": config["x_access_token"],
            "Content-Type": config["content_type"]
        }
        self.api_key = config.get("x_api_key", "")
        self.channel_id = config.get("channel_id", "")
        self.tsfc_accept_language = config.get("tsfc_accept_language", "en-US")

    def post(self, path, body=None, use_api_key=False, use_channel_id=False,
             use_accept_language=False, params=None):
        url = f"{self.base_url}{path}"
        headers = self.headers.copy()
        if use_api_key:
            headers["x-api-key"] = self.api_key
        if use_channel_id:
            headers["channelid"] = self.channel_id
        if use_accept_language:
            headers["TSFC-Accept-Language"] = self.tsfc_accept_language
        response = requests.post(url, headers=headers, json=body, params=params)
        return response
