from django.apps import AppConfig


class PlanesConfig(AppConfig):
    name = 'planes'

    def ready(self):
        from django.db import connection
        connection.features.can_return_rows_from_insert = False