import configparser
import os

def read_config(section, key):
    config = configparser.ConfigParser()
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_path, "configuration", "config.ini")
    config.read(config_path)
    return config.get(section, key)
