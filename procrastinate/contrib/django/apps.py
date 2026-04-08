from __future__ import annotations

from collections.abc import Iterable

from django import apps
from django.utils import module_loading

import procrastinate

from . import django_connector, procrastinate_app, settings


class ProcrastinateConfig(apps.AppConfig):
    name = "procrastinate.contrib.django"
    label = "procrastinate"

    def ready(self) -> None:
        pass

    @property
    def app(self) -> procrastinate.App:
        pass


def get_import_paths() -> Iterable[str]:
    pass


def create_app(blueprint: procrastinate.Blueprint) -> procrastinate.App:
    pass
