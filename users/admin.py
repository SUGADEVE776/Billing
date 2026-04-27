from django.contrib import admin
from users.models import User
from django.apps import apps

all_apps = apps.get_models()


for model in all_apps:
    try:
        admin.site.register(model)
    except admin.sites.AlreadyRegistered:
        pass