"""
WSGI config for contentgen project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'contentgen.settings')

application = get_wsgi_application()
