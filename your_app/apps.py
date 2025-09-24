from django.apps import AppConfig

class YourAppConfig(AppConfig):
    name = "your_app"
    verbose_name = "Your Open edX Plugin"

    # Optional: URL integration for LMS/CMS
    plugin_app = {
        "url_config": {
            "lms.djangoapp": {"namespace": "your_app", "relative_path": "urls"},
        },
    }
