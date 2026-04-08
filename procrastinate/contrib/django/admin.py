from __future__ import annotations

import json
from typing import Any

from django.apps import apps
from django.contrib import admin
from django.db.models import Prefetch, QuerySet
from django.http.request import HttpRequest
from django.template.loader import render_to_string
from django.utils import timezone
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from procrastinate import App, utils
from procrastinate.contrib.django.apps import ProcrastinateConfig
from procrastinate.jobs import Status

from . import models

JOB_STATUS_EMOJI_MAPPING = {
    "todo": "🗓️",
    "doing": "🚂",
    "failed": "❌",
    "succeeded": "✅",
    "cancelled": "🤚",
    "aborting": "🔌🕑️",  # legacy, not used anymore
    "aborted": "🔌",
}


class ProcrastinateEventInline(admin.StackedInline):
    model = models.ProcrastinateEvent


@admin.register(models.ProcrastinateJob)
class ProcrastinateJobAdmin(admin.ModelAdmin):
    fields = [
        "pk",
        "short_task_name",
        "pretty_args",
        "pretty_status",
        "queue_name",
        "lock",
        "queueing_lock",
        "priority",
        "scheduled_at",
        "attempts",
    ]
    list_display = [
        "pk",
        "short_task_name",
        "pretty_args",
        "pretty_status",
        "summary",
    ]
    list_filter = [
        "status",
        "queue_name",
        "task_name",
        "lock",
        "queueing_lock",
        "scheduled_at",
        "priority",
    ]
    inlines = [ProcrastinateEventInline]

    def get_readonly_fields(
        self, request: Any, obj: models.ProcrastinateJob | None = None
    ):
        pass

    def has_change_permission(
        self, request: Any, obj: models.ProcrastinateJob | None = None
    ):
        pass

    def has_add_permission(
        self, request: Any, obj: models.ProcrastinateJob | None = None
    ):
        pass

    def has_delete_permission(
        self, request: Any, obj: models.ProcrastinateJob | None = None
    ):
        pass

    def get_queryset(self, request: Any):
        pass

    @admin.display(description="Status")
    def pretty_status(self, instance: models.ProcrastinateJob) -> str:
        pass

    @admin.display(description="Task Name")
    def short_task_name(self, instance: models.ProcrastinateJob) -> str:
        pass

    @admin.display(description="Args")
    def pretty_args(self, instance: models.ProcrastinateJob) -> str:
        pass

    @admin.display(description="Summary")
    def summary(self, instance: models.ProcrastinateJob) -> str:
        pass

    @admin.action(description="Retry Job")
    def retry(self, request: HttpRequest, queryset: QuerySet[models.ProcrastinateJob]):
        pass

    @admin.action(description="Cancel Job (only 'todo' jobs)")
    def cancel(self, request: HttpRequest, queryset: QuerySet[models.ProcrastinateJob]):
        app_config: ProcrastinateConfig = apps.get_app_config("procrastinate")  # pyright: ignore [reportAssignmentType]
        p_app: App = app_config.app
        for job in queryset.filter(status=Status.TODO.value):
            p_app.job_manager.cancel_job_by_id(job.id, abort=False)

    @admin.action(description="Abort Job (includes 'todo' & 'doing' jobs)")
    def abort(self, request: HttpRequest, queryset: QuerySet[models.ProcrastinateJob]):
        pass

    actions = [retry, cancel, abort]
