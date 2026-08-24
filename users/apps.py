from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_feild = 'django.db.models.BigA'
    name = 'users'

    def ready(self):
        import users.signals
