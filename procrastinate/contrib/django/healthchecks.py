from __future__ import annotations

from asgiref import sync
from django.core import exceptions as django_exceptions
from django.db import connections
from django.db import utils as db_utils
from django.db.migrations import executor as executor_module

from procrastinate import app as procrastinate_app
from procrastinate import exceptions

from . import app as django_app
from . import settings


@sync.sync_to_async
def healthchecks(app: procrastinate_app.App):
    pass
