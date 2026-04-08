from __future__ import annotations

import asyncio
import datetime
import json
import threading
from collections import Counter
from collections.abc import Coroutine, Iterable, Iterator
from itertools import count
from typing import Any, Literal

from procrastinate import (
    connector,
    exceptions,
    jobs,
    manager,
    schema,
    sql,
    types,
    utils,
)

JobRow = dict[str, Any]
EventRow = dict[str, Any]


class InMemoryConnector(connector.BaseAsyncConnector):
    """
    An InMemoryConnector may be used for testing only. Tasks are not
    persisted and will be lost when the process ends.

    While implementing the Connector interface, it also adds a few
    methods and attributes to ease testing.
    """

    def __init__(self) -> None:
        self.reset()
        self.reverse_queries = {value: key for key, value in sql.queries.items()}
        self.reverse_queries[schema.SchemaManager.get_schema()] = "apply_schema"
        #: Mapping of ``{<job id>: <Job database row as a dictionary>}``
        self.jobs: dict[int, JobRow] = {}
        self._loop: asyncio.AbstractEventLoop | None = None
        self._loop_thread_id: int | None = None

    def reset(self) -> None:
        """
        Removes anything the in-memory pseudo-database contains, to ensure test
        independence.
        """
        pass

    def get_sync_connector(self) -> connector.BaseConnector:
        return self

    async def generic_execute(
        self, query: str, suffix: Literal["run", "one", "all"], **arguments: Any
    ) -> Any:
        """
        Calling a query will call the <query_name>_<suffix> method
        on this class. Suffix is "run" if no result is expected,
        "one" if a single result, and "all" if multiple results.
        """
        query_name = self.reverse_queries[query]
        self.queries.append((query_name, arguments))
        return await getattr(self, f"{query_name}_{suffix}")(**arguments)

    def make_dynamic_query(self, query: str, **identifiers: str) -> str:
        pass

    async def execute_query_async(self, query: str, **arguments: Any) -> None:
        await self.generic_execute(query, "run", **arguments)

    async def execute_query_one_async(
        self, query: str, **arguments: Any
    ) -> dict[str, Any]:
        return await self.generic_execute(query, "one", **arguments)

    async def execute_query_all_async(
        self, query: str, **arguments: Any
    ) -> list[dict[str, Any]]:
        return await self.generic_execute(query, "all", **arguments)

    def execute_query_all_with_connection(
        self, connection: Any, query: str, **arguments: Any
    ) -> list[dict[str, Any]]:
        return utils.async_to_sync(self.execute_query_all_async, query, **arguments)

    async def execute_query_all_async_with_connection(
        self, connection: Any, query: str, **arguments: Any
    ) -> list[dict[str, Any]]:
        return await self.execute_query_all_async(query, **arguments)

    async def listen_notify(
        self, on_notification: connector.Notify, channels: Iterable[str]
    ) -> None:
        self.on_notification = on_notification
        self.notify_channels = list(channels)

    def open(self, pool: connector.Pool | None = None) -> None:
        pass

    async def open_async(self, pool: connector.Pool | None = None) -> None:
        """
        Save the current event loop and its thread id so that later notifications
        can be scheduled on this loop.
        """
        self._loop = asyncio.get_running_loop()
        self._loop_thread_id = threading.get_ident()
        self.states.append("open_async")

    def close(self) -> None:
        pass

    async def close_async(self) -> None:
        pass

    # End of BaseConnector methods

    async def defer_jobs_all(self, jobs: list[types.JobToDefer]) -> list[JobRow]:
        # We check the queueing locks upfront so that no job is inserted into
        # the queue if the constraint is violated (simulating a database
        # rollback).
        pass

    async def defer_periodic_job_one(
        self,
        queue: str,
        task_name: str,
        priority: int,
        args: types.JSONDict,
        defer_timestamp: int,
        lock: str | None,
        queueing_lock: str | None,
        periodic_id: str,
    ) -> JobRow:
        # If the periodic task has already been deferred for this timestamp
        pass

    @property
    def current_locks(self) -> Iterable[str]:
        pass

    @property
    def finished_jobs(self) -> list[JobRow]:
        pass

    async def _notify(self, queue_name: str, notification: jobs.Notification) -> None:
        """
        Instead of directly awaiting on_notification, we check the current thread.
        If we are not on the same thread as the one where the loop was saved,
        we schedule the notification on the correct loop.
        """
        pass

    async def fetch_job_one(
        self, queues: Iterable[str] | None, worker_id: int
    ) -> dict[str, Any]:
        pass

    async def finish_job_run(self, job_id: int, status: str, delete_job: bool) -> None:
        pass

    async def cancel_job_one(
        self, job_id: int, abort: bool, delete_job: bool
    ) -> dict[str, Any]:
        pass

    async def get_job_status_one(self, job_id: int) -> dict[str, Any]:
        pass

    async def retry_job_run(
        self,
        job_id: int,
        retry_at: datetime.datetime,
        new_priority: int | None = None,
        new_queue_name: str | None = None,
        new_lock: str | None = None,
    ) -> None:
        pass

    async def select_stalled_jobs_by_started_all(
        self, nb_seconds: int, queue: str, task_name: str
    ) -> Iterator[JobRow]:
        pass

    async def select_stalled_jobs_by_heartbeat_all(
        self, queue: str, task_name: str, seconds_since_heartbeat: int
    ):
        pass

    async def delete_old_jobs_run(
        self, nb_hours: int, queue: str, statuses: Iterable[str]
    ):
        pass

    async def listen_for_jobs_run(self) -> None:
        pass

    async def apply_schema_run(self) -> None:
        pass

    async def list_jobs_all(self, **kwargs: Any):
        pass

    async def list_queues_all(self, **kwargs: Any):
        pass

    async def list_tasks_all(self, **kwargs: Any):
        pass

    async def list_locks_all(self, **kwargs: Any):
        pass

    async def list_jobs_to_abort_all(self, queue_name: str | None):
        pass

    async def set_job_status_run(self, id: int, status: str):
        pass

    async def check_connection_one(self):
        pass

    async def register_worker_one(self):
        pass

    async def unregister_worker_run(self, worker_id: int):
        pass

    async def update_heartbeat_run(self, worker_id: int):
        pass

    async def prune_stalled_workers_all(self, seconds_since_heartbeat: int):
        pass
