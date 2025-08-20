from django.apps import AppConfig

class CatalogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'  # Or a suitable auto field
    name = 'accounts'  # Or 'apps.catalog' if nested