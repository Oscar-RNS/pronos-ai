# passenger_wsgi.py
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

# Set the settings module before importing anything that loads Django settings.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pronos_ai.settings.base')

from pronos_ai.wsgi import application  # noqa: E402,F401
