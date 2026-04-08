from __future__ import annotations

import time

from django.db import transaction

from procrastinate import App, Blueprint
from procrastinate.contrib.django import app

from .models import Book


@app.task(queue="index")
@transaction.atomic
def index_book(book_id: int):
    pass


# Showcasing a task using blueprints. This is not mandatory at all.
# The blueprint is loaded in PROCRASTINATE_ON_APP_READY
blueprint = Blueprint()


@blueprint.task(queue="index")
async def set_indexed(book_id: int):
    # Async ORM call
    pass


def on_app_ready(app: App):
    pass
