from __future__ import annotations

import pathlib
from importlib import resources
from typing import cast

from typing_extensions import LiteralString

from procrastinate import connector as connector_module

migrations_path = pathlib.Path(__file__).parent / "sql" / "migrations"


class SchemaManager:
    def __init__(self, connector: connector_module.BaseConnector):
        self.connector = connector

    @staticmethod
    def get_schema() -> LiteralString:
        # procrastinate takes full responsibility for the queries, we
        # can safely vouch for them being as safe as if they were
        # defined in the code itself.
        pass

    @staticmethod
    def get_migrations_path() -> str:
        pass

    def apply_schema(self) -> None:
        pass

    async def apply_schema_async(self) -> None:
        pass
