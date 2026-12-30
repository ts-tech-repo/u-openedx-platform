from pathlib import Path

from django.apps import AppConfig
from django.conf import settings


class CustomCmsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "custom_cms"

    def ready(self):
        from common.djangoapps.edxmako import LOOKUP, add_lookup

        templates_dir = Path(settings.CUSTOM_CMS_ROOT / "templates").resolve()
        lookup = LOOKUP.get("main")
        registered_dirs = (
            {Path(directory).resolve() for directory in lookup.directories}
            if lookup
            else set()
        )

        if templates_dir not in registered_dirs:
            add_lookup("main", str(templates_dir), prepend=True)