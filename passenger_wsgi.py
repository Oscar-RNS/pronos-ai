# passenger_wsgi.py
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from pronos_ai.wsgi import application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pronos_ai.settings.production')
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()