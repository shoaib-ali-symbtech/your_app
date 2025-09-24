# apps.py
from django.apps import AppConfig

class CustomPluginAPIConfig(AppConfig):
    name = "your_app"

    def ready(self):
        # Safe: runs after Django setup
        from . import signals
