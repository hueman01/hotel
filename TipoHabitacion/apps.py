from django.apps import AppConfig


class TipohabitacionConfig(AppConfig):
    name = 'TipoHabitacion'

    def ready(self):
        from . import signals  # noqa: F401
