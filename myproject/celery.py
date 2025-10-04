# import os
# from celery import Celery

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

# app = Celery('myproject')
# app.config_from_object('django.conf:settings', namespace='CELERY')
# app.autodiscover_tasks()

# myproject/celery.py
# myproject/celery.py
# celery.py
import os
from celery import Celery

# ✅ Correct Django settings path (only once)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

app = Celery("myproject")

# ✅ Broker configuration (your Redis on port 6380)
app.conf.broker_url = "redis://127.0.0.1:6380/0"

# ✅ Load settings from Django settings file (optional but recommended)
app.config_from_object("django.conf:settings", namespace="CELERY")

# ✅ Automatically discover tasks in all installed apps
app.autodiscover_tasks()


@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
