import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.api_client import APIClient


def before_all(context):
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", "env.json")
    with open(config_path) as f:
        config = json.load(f)
    context.client = APIClient(config)


def before_scenario(context, scenario):
    context.cart_id = None
    context.response = None
