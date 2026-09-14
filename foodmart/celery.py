from celery import Celery
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE" , "foodmart.settings")

app = Celery("foodmart")

app.config_from_object("django.conf:settings" , namespace = "CELERY")

app.autodiscover_tasks()