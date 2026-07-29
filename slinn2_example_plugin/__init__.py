from slinn.slinn_app_api import SlinnAppAPI
import sys
import importlib


app = SlinnAppAPI('.', package=__package__)


if 'slinn2_example_plugin.app' not in sys.modules:
    from slinn2_example_plugin.app import dp
else:
    dp = importlib.reload(sys.modules['slinn2_example_plugin.app']).dp
