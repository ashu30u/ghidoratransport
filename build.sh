#!/usr/bin/env bash
# exit on error and print all executed commands
set -ex

export PYTHONIOENCODING=utf-8
export PYTHONUTF8=1
export LANG=C.UTF-8
export LC_ALL=C.UTF-8

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate --fake-initial --no-input
python auto_migrate_review_columns.py || true
python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ghidora_transport.settings'); django.setup(); from django.contrib.auth import get_user_model; U = get_user_model(); u, _ = U.objects.get_or_create(username='ghidora', defaults={'is_staff': True, 'is_superuser': True}); u.is_staff = True; u.is_superuser = True; u.set_password('ghidor@1234'); u.save()"
