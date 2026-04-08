from __future__ import annotations

import argparse
import asyncio
import contextlib
import os
import sys
from typing import Any

from django.core.management.base import BaseCommand

from procrastinate import cli
from procrastinate.contrib.django import app, django_connector, healthchecks


class Command(BaseCommand):
    help = "Access procrastinate commands"

    def add_arguments(self, parser: argparse.ArgumentParser):
        self._django_options = {a.dest for a in parser._actions}  # pyright: ignore[reportUninitializedInstanceVariable]
        cli.add_arguments(
            parser,
            include_app=False,
            include_schema=False,
            custom_healthchecks=healthchecks.healthchecks,
        )

    suppressed_base_arguments = {"-v", "--version"}

    def handle(self, *args: Any, **kwargs: Any):
        pass
