from __future__ import annotations

from typing import Any

from sphinx.application import Sphinx
from sphinx.ext.autodoc import FunctionDocumenter

from procrastinate import tasks


class ProcrastinateTaskDocumenter(FunctionDocumenter):
    objtype = "procrastinate_task"
    directivetype = "function"
    member_order = 40

    @classmethod
    def can_document_member(
        cls,
        member: Any,
        membername: str,
        isattr: bool,
        parent: Any,
    ) -> bool:
        pass


def setup(app: Sphinx):
    pass
